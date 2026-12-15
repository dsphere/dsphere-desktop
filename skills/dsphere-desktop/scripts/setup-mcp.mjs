#!/usr/bin/env node
// Run from a verified Skill. A client owns its settings, the native executable
// owns OS registration, and this helper only stages the fixed stdio transport.
import { spawnSync } from 'node:child_process'
import { createHash, randomUUID } from 'node:crypto'
import { existsSync, lstatSync, mkdirSync, readFileSync, realpathSync, writeFileSync, linkSync, unlinkSync } from 'node:fs'
import { basename, dirname, join, resolve, toNamespacedPath } from 'node:path'
import { fileURLToPath } from 'node:url'
import { hostPlatform, verifyPackage } from './verify-package.mjs'

const fail = code => { throw new Error(code) }
const sha = bytes => createHash('sha256').update(bytes).digest('hex')
const read = (path, limit = 262144) => {
  const meta = lstatSync(path)
  if (!meta.isFile() || !meta.size || meta.size > limit) fail('PACKAGE_INVALID')
  return readFileSync(path)
}
function publish(path, data) {
  const tmp = path + '.pending-' + randomUUID()
  try {
    writeFileSync(tmp, data, { flag: 'wx', mode: 0o700 })
    linkSync(tmp, path)
  } finally {
    if (existsSync(tmp)) unlinkSync(tmp)
  }
}

const binary = 'windows-x64/dsphere-desktop.exe'
export function windowsConnector(skill, channel, apply) {
  const name = channel === 'test' ? 'dsphere-desktop-test' : 'dsphere-desktop'
  if (basename(skill) !== name || !['test', 'production'].includes(channel)) fail('PACKAGE_INVALID')
  let root = dirname(skill)
  const installed = JSON.parse(read(join(skill, 'assets/native/manifest.json')))
  const digest = installed.artifacts.find(a => a.path === binary)?.sha256
  if (!/^[a-f0-9]{64}$/.test(digest)) fail('PACKAGE_INVALID')
  const parts = ['.dsphere-desktop-connect', name + '.stdio']
  const previous = join(root, ...parts, 'assets/native/manifest.json')
  if (existsSync(previous)) {
    const old = JSON.parse(read(previous))
    if (old.skillVersion !== installed.skillVersion || old.artifacts?.find(a => a.path === binary)?.sha256 !== digest) parts.push(digest)
  }
  for (const part of [...parts, 'assets', 'native', 'windows-x64']) {
    root = join(root, part)
    if (!existsSync(root)) {
      if (!apply) fail('MCP_SETUP_REQUIRED')
      mkdirSync(root, { mode: 0o700 })
    }
    if (!lstatSync(root).isDirectory() || realpathSync(root) !== root) fail('MCP_DIRECTORY_INVALID')
  }
  const assets = dirname(dirname(root))
  const command = join(root, 'dsphere-desktop.exe')
  const marker = join(assets, 'release-channel.json')
  const manifest = join(assets, 'native', 'manifest.json')
  if (!existsSync(command)) {
    if (!apply) fail('MCP_SETUP_REQUIRED')
    for (const [file, relative] of [[marker, 'release-channel.json'], [manifest, 'native/manifest.json'], [command, 'native/' + binary]]) {
      const data = read(join(skill, 'assets', relative), file === command ? 256 << 20 : 262144)
      if (!existsSync(file)) publish(file, data)
      if (!read(file, data.length).equals(data)) fail('MCP_COPY_CONFLICT')
    }
  }
  const meta = JSON.parse(read(manifest))
  const tag = JSON.parse(read(marker))
  const declared = meta.artifacts?.filter(a => a.path === binary)
  if (tag.schemaVersion !== 1 || tag.channel !== channel || meta.schemaVersion !== 1 || !/^\d+\.\d+\.\d+$/.test(meta.skillVersion)
    || declared?.length !== 1) fail('MCP_COPY_CONFLICT')
  const data = read(command, 256 << 20)
  if (meta.skillVersion !== installed.skillVersion || declared[0].sha256 !== digest || data.length !== declared[0].size || sha(data) !== digest) fail('MCP_COPY_CONFLICT')
  return command
}

function native(command, args) {
  const result = spawnSync(command, ['integrations', ...args], { encoding: 'utf8', windowsHide: true, timeout: 60000, maxBuffer: 65536 })
  if (result.status !== 0) {
    const code = result.stderr?.trim()
    fail(/^[A-Z_]{3,64}$/.test(code) ? code : 'DESKTOP_SETUP_FAILED')
  }
  return JSON.parse(result.stdout)
}

export function setup(skill, mode, invoke = native, platform = hostPlatform()) {
  if (!['--check', '--confirmed', '--switch'].includes(mode) || !['windows-x64', 'macos-arm64'].includes(platform)) fail('SETUP_ARGUMENT_INVALID')
  const report = verifyPackage(skill, { platform })
  if (!report.ok || report.checks.some(c => c.status !== 'pass') || realpathSync(skill) !== skill) fail('PACKAGE_INVALID')
  const channel = JSON.parse(read(join(skill, 'assets/release-channel.json'))).channel
  const name = channel === 'test' ? 'dsphere-desktop-test' : 'dsphere-desktop'
  if (basename(skill) !== name) fail('PACKAGE_INVALID')
  const win = platform === 'windows-x64'
  const program = join(skill, 'assets/native', win ? binary : 'macos-arm64/DSphere Desktop.app/Contents/MacOS/dsphere-desktop')
  const registration = ['native-host', 'install']
  const check = () => invoke(program, [...registration, '--check'])
  let answer
  try { answer = check() } catch (error) {
    if (mode === '--check' || !(error.message === 'REGISTRATION_MISSING'
      || (mode === '--switch' && error.message === 'REGISTRATION_NOT_VERIFIED'))) throw error
    invoke(program, registration)
    answer = check()
  }
  const expected = channel === 'test' ? 'com.dsphere.desktop_test' : 'com.dsphere.desktop'
  const meta = JSON.parse(read(join(skill, 'assets/native/manifest.json')))
  if (!answer.registered || answer.host !== expected || answer.version !== meta.skillVersion) fail('REGISTRATION_NOT_VERIFIED')
  const command = win ? windowsConnector(skill, channel, mode !== '--check') : program
  const descriptor = invoke(program, ['descriptor', '--json'])
  if (descriptor.schemaVersion !== 1 || descriptor.name !== name || descriptor.transport !== 'stdio'
    || JSON.stringify(descriptor.args) !== JSON.stringify(['mcp','serve','--stdio']) || typeof descriptor.command !== 'string'
    || toNamespacedPath(realpathSync(descriptor.command)) !== toNamespacedPath(realpathSync(program))) fail('MCP_DESCRIPTOR_INVALID')
  return { status: 'local-setup-complete', version: answer.version, browser: 'verify', client: 'verify',
    descriptor: { schemaVersion: 1, name, transport: 'stdio', command, args: descriptor.args } }
}

if (process.argv[1] && realpathSync(resolve(process.argv[1])) === fileURLToPath(import.meta.url)) {
  try {
    if (process.argv.length !== 3) fail('SETUP_ARGUMENT_INVALID')
    console.log(JSON.stringify(setup(resolve(dirname(fileURLToPath(import.meta.url)), '..'), process.argv[2])))
  } catch (error) {
    console.log(JSON.stringify({ status: 'blocked', code: /^[A-Z_]{3,64}$/.test(error.message) ? error.message : 'DESKTOP_SETUP_FAILED' }))
    process.exitCode = 2
  }
}
