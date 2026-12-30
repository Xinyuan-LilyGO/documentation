#!/usr/bin/env node

import { execFileSync } from 'node:child_process'
import { existsSync, mkdirSync } from 'node:fs'
import { networkInterfaces } from 'node:os'
import { dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { spawn } from 'node:child_process'

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const certDir = resolve(repoRoot, '.vitepress/dev-cert')
const certPath = resolve(certDir, 'lan-cert.pem')
const keyPath = resolve(certDir, 'lan-key.pem')

function findLanAddress() {
  let interfaces
  try {
    interfaces = networkInterfaces()
  } catch {
    return '127.0.0.1'
  }
  for (const entries of Object.values(interfaces)) {
    for (const entry of entries || []) {
      if (entry.family === 'IPv4' && !entry.internal) return entry.address
    }
  }
  return '127.0.0.1'
}

const lanAddress = process.env.LILYGO_DEV_HOST || findLanAddress()
if (!/^\d{1,3}(?:\.\d{1,3}){3}$/.test(lanAddress)) {
  console.error(`LILYGO_DEV_HOST must be an IPv4 address, received: ${lanAddress}`)
  process.exit(1)
}

mkdirSync(certDir, { recursive: true })
execFileSync('openssl', [
  'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '30',
  '-keyout', keyPath,
  '-out', certPath,
  '-subj', `/CN=${lanAddress}`,
  '-addext', `subjectAltName=DNS:localhost,IP:127.0.0.1,IP:${lanAddress}`,
], { cwd: repoRoot, stdio: 'ignore' })

const vitepressBin = resolve(repoRoot, 'node_modules/vitepress/bin/vitepress.js')
if (!existsSync(vitepressBin)) {
  console.error('VitePress is not installed. Run npm install first.')
  process.exit(1)
}

const cliArgs = process.argv.slice(2)
const cliPortIndex = cliArgs.findIndex((argument) => argument === '--port')
const cliPort = cliPortIndex >= 0 ? cliArgs[cliPortIndex + 1] : cliArgs.find((argument) => argument.startsWith('--port='))?.split('=').slice(1).join('=')
const port = cliPort || process.env.LILYGO_DEV_PORT || '5173'
const viteArgs = ['dev', '--host', '0.0.0.0']
if (!cliPort) viteArgs.push('--port', port)
viteArgs.push(...cliArgs)
console.log(`LAN HTTPS documentation server: https://${lanAddress}:${port}`)
if (lanAddress === '127.0.0.1') {
  console.log('No LAN IPv4 address was detected. Set LILYGO_DEV_HOST to the server address when another device needs to connect.')
}
console.log('The certificate is self-signed. Open the URL once and accept the browser certificate warning before testing Web Serial/WebUSB.')
console.log(`Certificate file: ${certPath}`)

const child = spawn(process.execPath, [vitepressBin, ...viteArgs], {
  cwd: repoRoot,
  stdio: 'inherit',
  env: {
    ...process.env,
    LILYGO_DEV_HTTPS_CERT: certPath,
    LILYGO_DEV_HTTPS_KEY: keyPath,
    LILYGO_DEV_PORT: port,
  },
})

child.on('exit', (code, signal) => {
  if (signal) process.kill(process.pid, signal)
  else process.exit(code ?? 1)
})
