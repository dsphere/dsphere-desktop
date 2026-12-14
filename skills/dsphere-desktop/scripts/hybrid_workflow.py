"""Local, serial handoff between two independently authorized MCP clients.

Each call advances at most one owner mutation. Pass bound call_tool(name, args)
callbacks returning decoded ToolOutput or MCP CallToolResult dictionaries.
No runtime launch, credential storage, browser content transfer or automatic retry.
"""
import hashlib
import hmac
import json
import re
import secrets
import sqlite3
from pathlib import Path


def _require(condition, code="OWNER_RESPONSE_INVALID"):
    if not condition:
        raise ValueError(code)


def _id(value):
    return isinstance(value, str) and re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", value) is not None


def _decode(reply, browser):
    _require(isinstance(reply, dict) and not reply.get("isError"))
    if "content" in reply and "ok" not in reply:
        reply = json.loads(reply["content"][0]["text"])
    _require(reply.get("ok") is True and not reply.get("error"), "OWNER_REFUSED")
    result = reply["data"]["data"] if browser else reply["result"]
    _require(isinstance(result, dict))
    return result


def _validate(steps, values, instances):
    _require(type(steps) is list and 2 <= len(steps) <= 20, "PLAN_INVALID")
    _require(type(instances) is dict and set(instances) == {"browser", "desktop"}
             and all(_id(i) for i in instances.values()), "INSTANCE_INVALID")
    previous, names = None, set()
    for step in steps:
        _require(type(step) is dict and set(step) == {"owner", "workflow", "version", "map"},
                 "STEP_INVALID")
        owner = step["owner"]
        _require(owner in ("browser", "desktop") and owner != previous, "OWNER_INVALID")
        previous = owner
        _require(_id(step["workflow"]) and type(step["version"]) is int
                 and 0 <= step["version"] <= 2**53 - 1, "VERSION_INVALID")
        if owner == "desktop":
            _require(len(step["workflow"]) <= 48 and 1 <= step["version"] <= 256, "VERSION_INVALID")
        mapping = step["map"]
        _require(type(mapping) is dict and len(mapping) <= 32, "MAPPING_INVALID")
        for field, key in mapping.items():
            valid = (isinstance(field, str) and field.isprintable() and 1 <= len(field) <= 256
                     if owner == "browser" else _id(field) and len(field) <= 64)
            _require(valid and _id(key), "MAPPING_INVALID")
            names.add(key)
    _require(type(values) is dict and set(values) == names, "INPUTS_MISMATCH")
    for value in values.values():
        _require(isinstance(value, str) and "\0" not in value and 0 < len(value.encode()) <= 4096,
                 "INPUT_INVALID")


class HybridRun:
    """One private SQLite file per run. Keep the binding key outside the journal."""

    def __init__(self, path, *, steps, values, instances, key, browser, desktop,
                 resume=False, desktop_session=None, browser_token=None):
        _validate(steps, values, instances)
        _require(type(key) is bytes and len(key) >= 32, "KEY_INVALID")
        _require(desktop_session is None or _id(desktop_session), "SESSION_INVALID")
        self.steps = json.loads(json.dumps(steps))
        self.values, self.instances = values.copy(), instances.copy()
        self.browser, self.desktop = browser, desktop
        self.session, self.token = desktop_session, browser_token
        self._key = key
        self.binding = self._mac([steps, values, instances])
        path = Path(path)
        if not resume:
            with path.open("xb"):
                pass
            path.chmod(0o600)
        self.db = sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True, timeout=3)
        self.db.execute("PRAGMA synchronous=FULL")
        try:
            if resume:
                self._load()
                if browser_token is not None:
                    _require(self.p["state"] == "waiting" and self.p["execution"] and _id(browser_token)
                             and 16 <= len(browser_token) <= 128, "TOKEN_INVALID")
            else:
                _require(browser_token is None, "TOKEN_INVALID")
                with self.db:
                    self.db.execute("CREATE TABLE progress (binding TEXT PRIMARY KEY, rev INTEGER, body TEXT, seal TEXT)")
                    p = self._fresh(0)
                    self.db.execute("INSERT INTO progress VALUES (?,0,?,?)",
                                    (self.binding, json.dumps(p), self._mac([self.binding, 0, p])))
                self._load()
        except Exception:
            self.db.close()
            raise

    def close(self):
        self.db.close()

    def _mac(self, value):
        data = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
        return hmac.new(self._key, data, hashlib.sha256).hexdigest()

    def _fresh(self, index):
        return dict(index=index, state="completed" if index == len(self.steps) else "ready",
                    run=secrets.token_hex(20), execution=None, cursor=0)

    def _load(self):
        _require(self.binding == self._mac([self.steps, self.values, self.instances]), "RUN_BINDING_CHANGED")
        row = self.db.execute("SELECT rev, body, seal FROM progress WHERE binding=?", (self.binding,)).fetchone()
        _require(row is not None, "RUN_BINDING_CHANGED")
        self.rev, body, seal = row
        self.p = json.loads(body)
        _require(hmac.compare_digest(seal, self._mac([self.binding, self.rev, self.p])), "JOURNAL_INVALID")
        return self.p.copy()

    def _save(self, **changes):
        updated = dict(self.p, **changes)
        with self.db:
            result = self.db.execute("UPDATE progress SET body=?, seal=?, rev=rev+1 WHERE binding=? AND rev=?",
                                     (json.dumps(updated), self._mac([self.binding, self.rev+1, updated]),
                                      self.binding, self.rev))
            _require(result.rowcount == 1, "RUN_CHANGED")
        self.rev += 1
        self.p = updated
        return updated.copy()

    def status(self):
        return self._load()

    def _browser(self, method, args, key=None):
        wire = {"method": "dsagent." + method, "args": args, "instanceId": self.instances["browser"]}
        if key:
            wire["idempotencyKey"] = key
        return _decode(self.browser("dsagent_invoke" if key else "dsagent_read", wire), True)

    def _desktop(self, method, params, read=False):
        wire = {"method": method, "params": params, "instance": self.instances["desktop"]}
        if self.session:
            wire["sessionId"] = self.session
        return _decode(self.desktop("dsdesktop_read" if read else "dsdesktop_invoke", wire), False)

    def _revision(self, step):
        ref = {"workflowId": step["workflow"]}
        info = self._browser("workflow.definition.get", dict(ref, nodeLimit=1))
        _require(info.get("workflowId") == step["workflow"]
                 and type(info.get("definitionVersion")) is int
                 and info["definitionVersion"] == step["version"], "BROWSER_VERSION_CHANGED")

    def _finish_leg(self):
        self.token = None
        return self._save(**self._fresh(self.p["index"] + 1))

    def _checkpoint(self, step, cp, inspected=False):
        _require(cp.get("workflow") == step["workflow"] and type(cp.get("version")) is int
                 and cp.get("version") == step["version"]
                 and cp.get("run") == self.p["run"] and type(cp.get("nextStep")) is int)
        if cp.get("state") == "stopped":
            return self._save(state="stopped")
        if cp.get("state") in ("unknown", "dispatching"):
            return self._save(state="unknown")
        _require(cp["state"] in ("ready", "completed"))
        if inspected and cp["nextStep"] == self.p["cursor"]:
            return self._save(state="unknown")
        _require(cp["nextStep"] == self.p["cursor"] + 1)
        if cp["state"] == "completed":
            # Consent must be released before switching back to the browser.
            return self._save(state="closing", cursor=cp["nextStep"])
        return self._save(state="ready", cursor=cp["nextStep"])

    def inspect(self):
        """Read-only at both owners. Never resubmit a dispatched request."""
        p = self._load()
        if p["state"] not in ("waiting", "sending", "unknown"):
            return p
        step = self.steps[p["index"]]
        if step["owner"] == "desktop":
            _require(self.session, "FRESH_DESKTOP_SESSION_REQUIRED")
            cp = self._desktop("workflow.status", {"run": p["run"]}, True)
            return self._checkpoint(step, cp, True)
        if not p["execution"]:
            return self._save(state="unknown")
        args = {"executionId": p["execution"]}
        if self.token:
            args["runToken"] = self.token
        info = self._browser("execution.get", args)
        _require(info.get("executionId") == p["execution"] and info.get("workflowId") == step["workflow"])
        state = info.get("state")
        if state == "completed":
            coverage = info.get("coverage") or {}
            if (info.get("error") or info.get("errorCode") or (info.get("toleratedFailures") or {}).get("count")
                    or coverage.get("shortfallKind") or coverage.get("degradedOutcomes")
                    or coverage.get("rowsUnsaved")):
                return self._save(state="blocked")
            self._revision(step)
            return self._finish_leg()
        if state in ("running", "pending", "paused"):
            return self._save(state="waiting")
        return self._save(state="stopped" if state == "stopped" else "blocked")

    def advance(self, *, authorized=False):
        """Authorize one transition only. Native prompts remain owner-operated."""
        p = self._load()
        _require(authorized is True, "AUTHORIZATION_REQUIRED")
        _require(p["state"] in ("ready", "closing"), "INSPECTION_REQUIRED")
        step = self.steps[p["index"]]
        if p["state"] == "closing":
            _require(self.session, "FRESH_DESKTOP_SESSION_REQUIRED")
            self._save(state="releasing")
            _require(self._desktop("session.close", {}).get("state") == "closed")
            self.session = None
            return self._finish_leg()
        args = {field: self.values[name] for field, name in step["map"].items()}
        if step["owner"] == "browser":
            _require(self.session is None, "CLOSE_DESKTOP_SESSION_FIRST")
            ref = {"workflowId": step["workflow"]}
            if args:
                available = self._browser("workflow.inputs.get", ref)
                _require(available.get("workflowId") == step["workflow"], "WORKFLOW_MISMATCH")
                fields = available["fields"]
                for field in args:
                    matches = [f for f in fields if f.get("fieldId") == field]
                    _require(len(matches) == 1 and matches[0].get("writable") is True, "FIELD_UNAVAILABLE")
            self._revision(step)
            wire = dict(ref, fieldValues=[{"fieldId": f, "value": v} for f, v in args.items()],
                        builtInRecovery=False, agentRepairHandoff=False)
        self._save(state="sending")
        try:
            if step["owner"] == "browser":
                result = self._browser("execution.run", wire, p["run"])
                _require(result.get("workflowId") == step["workflow"] and _id(result.get("executionId"))
                         and result.get("dispatch") in ("started", "waiting_for_person"))
                self.token = result.get("runToken")
                return self._save(state="waiting", execution=result["executionId"])
            result = self._desktop("workflow.advance", dict(workflow=step["workflow"],
                version=step["version"], run=p["run"], inputs=args, start=p["cursor"] == 0))
            self.session = result.get("sessionId")
            _require(self.session is None or _id(self.session))
            if result.get("state") != "advanced":
                return self._save(state="unknown" if result.get("checkpoint", {}).get("state")
                                  in ("unknown", "dispatching") else "blocked")
            _require(self.session)
            _require(result.get("result", {}).get("effect") in ("verified","already-satisfied"))
            return self._checkpoint(step, result["checkpoint"])
        except Exception:
            self._save(state="unknown")
            raise ValueError("OUTCOME_UNKNOWN") from None

    def cancel(self):
        """Fence later legs before requesting stop. Never infer an unknown effect."""
        p = self._load()
        if p["state"] in ("completed","stopped","cancelling","cancel-unknown"):
            return p
        step = self.steps[p["index"]]
        self._save(state="cancelling")
        uncertain = p["state"] in ("sending","unknown","releasing")
        try:
            if step["owner"] == "browser" and p["execution"] and p["state"] == "waiting":
                result = self._browser("execution.stop", {"executionId":p["execution"]}, p["run"] + "-stop")
                _require(result.get("executionId") == p["execution"] and result.get("status") == "stopped")
            if step["owner"] == "desktop":
                if p["cursor"] and p["state"] == "ready" and self.session:
                    result = self._desktop("workflow.stop", {"run":p["run"]})
                    _require(result.get("run") == p["run"] and result.get("state") == "stopped")
                elif p["cursor"] and p["state"] == "ready":
                    uncertain = True
                if self.session:
                    _require(self._desktop("session.close", {}).get("state") == "closed")
                    self.session = None
        except Exception:
            uncertain = True
        return self._save(state="cancel-unknown" if uncertain else "stopped")
