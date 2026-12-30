<template>
  <section class="pff-card" :aria-label="t('产品固件下载与烧录', 'Product firmware download and flashing')">
    <div class="pff-header">
      <div>
        <div class="pff-kicker">LILYGO Spark</div>
        <h3 class="pff-title">{{ t('固件下载与烧录', 'Firmware download and flashing') }}</h3>
        <p class="pff-subtitle">
          {{ productLabel }}
          <span v-if="productId" class="pff-product-id">{{ productId }}</span>
        </p>
      </div>
      <a class="pff-spark-link" href="https://github.com/Xinyuan-LilyGO/LILYGO-Spark" target="_blank" rel="noreferrer">
        {{ t('了解 LILYGO Spark', 'About LILYGO Spark') }}
      </a>
    </div>

    <div v-if="loading" class="pff-message" aria-live="polite">
      {{ t('正在加载固件清单…', 'Loading firmware catalog…') }}
    </div>

    <div v-else-if="loadError" class="pff-message pff-error" role="alert">
      {{ t('固件清单暂时无法加载。请直接打开 LILYGO Spark 固件中心。', 'The firmware catalog is temporarily unavailable. Open the LILYGO Spark Firmware Center instead.') }}
      <a href="https://github.com/Xinyuan-LilyGO/LILYGO-Spark" target="_blank" rel="noreferrer">
        {{ t('打开 Spark', 'Open Spark') }}
      </a>
    </div>

    <div v-else-if="!productId || !productKnown" class="pff-message">
      {{ t('Spark 清单中暂未登记此产品的固件。', 'This product is not currently listed in the Spark firmware catalog.') }}
      <a href="https://github.com/Xinyuan-LilyGO/LILYGO-Spark" target="_blank" rel="noreferrer">
        {{ t('浏览完整固件中心', 'Browse the full firmware center') }}
      </a>
    </div>

    <div v-else-if="programs.length === 0" class="pff-message">
      {{ t('此产品目前没有可下载的固件。', 'No downloadable firmware is currently listed for this product.') }}
      <a href="https://github.com/Xinyuan-LilyGO/LILYGO-Spark" target="_blank" rel="noreferrer">
        {{ t('打开 Spark 固件中心', 'Open the Spark Firmware Center') }}
      </a>
    </div>

    <div v-else class="pff-body">
      <div class="pff-fields">
        <label class="pff-field">
          <span>{{ t('固件', 'Firmware') }}</span>
          <select v-model="selectedProgramId" :disabled="busy">
            <option v-for="program in programs" :key="program.id" :value="program.id">
              {{ program.name }}
            </option>
          </select>
        </label>
        <label class="pff-field">
          <span>{{ t('版本', 'Version') }}</span>
          <select v-model="selectedVersionIndex" :disabled="busy || versions.length < 2">
            <option v-for="(version, index) in versions" :key="versionKey(version, index)" :value="index">
              {{ version.version || version.filename || t('未命名版本', 'Unnamed version') }}
            </option>
          </select>
        </label>
      </div>

      <div v-if="selectedVersion" class="pff-details">
        <div class="pff-detail-main">
          <strong>{{ selectedProgram?.name }}</strong>
          <span v-if="selectedVersion.filename">{{ selectedVersion.filename }}</span>
        </div>
        <div class="pff-detail-meta">
          <span v-if="selectedVersion.size">{{ formatBytes(selectedVersion.size) }}</span>
          <span v-if="formatTypes(selectedProgram?.type)">{{ formatTypes(selectedProgram?.type) }}</span>
          <span v-if="selectedVersion.flash_address">{{ t('地址', 'Address') }} {{ selectedVersion.flash_address }}</span>
          <span v-if="selectedVersion.sha256">SHA-256 {{ selectedVersion.sha256.slice(0, 12) }}…</span>
        </div>
        <p v-if="selectedProgram?.description" class="pff-description">{{ selectedProgram.description }}</p>
      </div>

      <div v-if="!isEspTarget" class="pff-notice">
        {{ t('该清单项不是 ESP32 固件，网页烧录器仅支持 ESP32 系列。请使用 Spark 或硬件厂商指定的工具。', 'This catalog item is not an ESP32 firmware. The web flasher supports ESP32-family targets only. Use Spark or the tool specified by the hardware vendor.') }}
      </div>
      <div v-else-if="!secureContext" class="pff-notice">
        {{ t('局域网烧录需要 HTTPS 安全上下文。请使用 npm run dev:lan 启动开发服务器，再通过 https://局域网IP:5173 访问。', 'LAN flashing requires an HTTPS secure context. Run npm run dev:lan and open the site at https://LAN-IP:5173.') }}
      </div>
      <div v-else-if="!serialSupported" class="pff-notice">
        {{ t('网页烧录需要桌面版 Chrome 或 Edge，并使用支持数据传输的 USB 线。', 'Web flashing requires desktop Chrome or Edge and a USB cable that supports data transfer.') }}
      </div>

      <div class="pff-actions">
        <a
          v-if="firmwareUrl"
          class="pff-button pff-button-secondary"
          :href="firmwareUrl"
          target="_blank"
          rel="noreferrer"
        >
          {{ t('下载固件', 'Download firmware') }}
        </a>
        <button class="pff-button pff-button-secondary" type="button" :disabled="busy || !isEspTarget || !serialSupported" @click="connectDevice">
          {{ connected ? t('已连接', 'Connected') : t('连接设备', 'Connect device') }}
        </button>
        <button class="pff-button pff-button-primary" type="button" :disabled="busy || !selectedVersion || !isEspTarget || !serialSupported" @click="flashSelected">
          {{ flashing ? t('烧录中…', 'Flashing…') : t('下载并烧录', 'Download and flash') }}
        </button>
        <button v-if="connected" class="pff-button pff-button-quiet" type="button" :disabled="busy" @click="disconnectDevice">
          {{ t('断开', 'Disconnect') }}
        </button>
      </div>

      <div v-if="busy || statusMessage" class="pff-status" aria-live="polite">
        <div v-if="busy" class="pff-progress-track"><div class="pff-progress-bar" :style="{ width: `${progress}%` }"></div></div>
        <span>{{ statusMessage }}</span>
      </div>
      <p v-if="statusError" class="pff-status-error" role="alert">{{ statusError }}</p>
    </div>

    <div class="pff-footer">
      <span v-if="manifestGeneratedAt">{{ t('清单更新于', 'Catalog updated') }} {{ formatDate(manifestGeneratedAt) }}</span>
      <span v-if="manifestSource === 'fallback'">{{ t('当前使用站点回退清单', 'Using the site fallback catalog') }}</span>
    </div>
  </section>
</template>

<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useData } from 'vitepress'

interface FirmwareVersion {
  version?: string
  filename?: string
  download_url?: string
  oss_url?: string
  size?: number
  md5?: string
  sha256?: string
  flash_address?: string
  chip?: string
}

interface FirmwareProgram {
  id: string
  name: string
  description?: string
  type?: string[] | string
  supported_product_ids?: string[]
  versions: FirmwareVersion[]
}

interface ProductEntry {
  product_id: string
  name?: string
  mcu?: string
}

interface FirmwareManifest {
  generated_at?: string
  product_list?: Array<{ products?: ProductEntry[] }>
  firmwares?: FirmwareProgram[]
}

const props = withDefaults(defineProps<{
  productId?: string
  manifestUrl?: string
  fallbackUrl?: string
}>(), {
  productId: '',
  manifestUrl: 'https://lilygo.oss-accelerate.aliyuncs.com/firmware_manifest_v2.json',
  fallbackUrl: '/data/lilygo-spark-firmware.json',
})

const { lang, frontmatter } = useData()
const manifest = ref<FirmwareManifest | null>(null)
const loading = ref(true)
const loadError = ref(false)
const manifestSource = ref<'official' | 'fallback' | ''>('')
const manifestGeneratedAt = ref('')
const selectedProgramId = ref('')
const selectedVersionIndex = ref(0)
const connected = ref(false)
const busy = ref(false)
const flashing = ref(false)
const progress = ref(0)
const statusMessage = ref('')
const statusError = ref('')
const rawCache = new Map<string, ArrayBuffer>()

let transport: any = null
let loader: any = null

const isZh = computed(() => String(lang.value || '').toLowerCase().startsWith('zh'))
const t = (zh: string, en: string) => isZh.value ? zh : en
const productId = computed(() => props.productId.trim())
const productLabel = computed(() => String(frontmatter.value?.title || productId.value || 'LILYGO'))

const productEntry = computed<ProductEntry | null>(() => {
  for (const group of manifest.value?.product_list || []) {
    const product = group.products?.find(item => item.product_id.trim() === productId.value)
    if (product) return product
  }
  return null
})

const productKnown = computed(() => productEntry.value !== null)
const programs = computed(() => (manifest.value?.firmwares || []).filter(program => {
  return (program.supported_product_ids || []).some(id => id.trim() === productId.value)
}))
const selectedProgram = computed(() => programs.value.find(program => program.id === selectedProgramId.value) || programs.value[0] || null)
const versions = computed(() => selectedProgram.value?.versions || [])
const selectedVersion = computed(() => versions.value[selectedVersionIndex.value] || versions.value[0] || null)
const firmwareUrl = computed(() => selectedVersion.value?.download_url || selectedVersion.value?.oss_url || '')
const secureContext = computed(() => typeof window !== 'undefined' && window.isSecureContext)
const serialSupported = computed(() => secureContext.value && typeof window !== 'undefined' && Boolean((navigator as any).serial))

const isEspTarget = computed(() => {
  const text = `${productEntry.value?.mcu || ''} ${selectedVersion.value?.chip || ''}`
  if (!text.trim()) return true
  return !/(K230|SF32|RP2040|RP2350|STM32|nRF52|NRF52|RTL87|BL61|Maix)/i.test(text)
})

watch(selectedProgramId, () => { selectedVersionIndex.value = 0 })
watch(programs, (items) => {
  if (!items.some(item => item.id === selectedProgramId.value)) selectedProgramId.value = items[0]?.id || ''
}, { immediate: true })
watch(versions, (items) => {
  if (selectedVersionIndex.value >= items.length) selectedVersionIndex.value = 0
})

function versionKey(version: FirmwareVersion, index: number) {
  return `${version.filename || version.version || 'version'}-${index}`
}

function formatBytes(bytes?: number) {
  if (!bytes || bytes < 1) return ''
  if (bytes < 1024) return `${bytes} B`
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`
  return `${(bytes / 1048576).toFixed(2)} MB`
}

function formatTypes(type?: string[] | string) {
  return Array.isArray(type) ? type.join(', ') : (type || '')
}

function formatDate(value: string) {
  const date = new Date(value)
  if (Number.isNaN(date.getTime())) return value.slice(0, 10)
  return date.toLocaleDateString(isZh.value ? 'zh-CN' : 'en-US')
}

async function fetchManifest(url: string) {
  const controller = new AbortController()
  const timer = window.setTimeout(() => controller.abort(), 8000)
  try {
    const response = await fetch(url, { signal: controller.signal, cache: 'no-store' })
    if (!response.ok) throw new Error(`HTTP ${response.status}`)
    return await response.json() as FirmwareManifest
  } finally {
    window.clearTimeout(timer)
  }
}

async function loadManifest() {
  loading.value = true
  loadError.value = false
  const sources: Array<{ url: string; kind: 'official' | 'fallback' }> = [
    { url: props.manifestUrl, kind: 'official' },
    { url: props.fallbackUrl, kind: 'fallback' },
  ].filter(source => Boolean(source.url))

  for (const source of sources) {
    try {
      const data = await fetchManifest(source.url)
      if (!Array.isArray(data.firmwares)) throw new Error('Invalid firmware manifest')
      manifest.value = data
      manifestGeneratedAt.value = data.generated_at || ''
      manifestSource.value = source.kind
      loading.value = false
      return
    } catch {
      // Try the next source. The official OSS object currently does not expose CORS.
    }
  }
  loading.value = false
  loadError.value = true
}

function setStatus(message: string, value = 0) {
  statusMessage.value = message
  progress.value = value
}

function byteString(buffer: ArrayBuffer) {
  const bytes = new Uint8Array(buffer)
  let result = ''
  const chunkSize = 0x8000
  for (let index = 0; index < bytes.length; index += chunkSize) {
    result += String.fromCharCode(...bytes.subarray(index, Math.min(index + chunkSize, bytes.length)))
  }
  return result
}

function findSignature(bytes: Uint8Array, signature: number, from: number) {
  for (let i = Math.min(from, bytes.length - 4); i >= 0; i--) {
    if (bytes[i] === (signature & 0xff) && bytes[i + 1] === ((signature >>> 8) & 0xff) && bytes[i + 2] === ((signature >>> 16) & 0xff) && bytes[i + 3] === ((signature >>> 24) & 0xff)) return i
  }
  return -1
}

async function extractZipFirmware(buffer: ArrayBuffer, expectedName?: string) {
  const bytes = new Uint8Array(buffer)
  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength)
  const end = findSignature(bytes, 0x06054b50, bytes.length - 22)
  if (end < 0) throw new Error(t('无法读取 ZIP 固件包。', 'Unable to read the ZIP firmware package.'))
  const entries = view.getUint16(end + 10, true)
  const centralOffset = view.getUint32(end + 16, true)
  let offset = centralOffset
  const candidates: Array<{ name: string; method: number; compressed: number; uncompressed: number; local: number }> = []
  for (let index = 0; index < entries && offset + 46 <= bytes.length; index++) {
    if (view.getUint32(offset, true) !== 0x02014b50) break
    const method = view.getUint16(offset + 10, true)
    const compressed = view.getUint32(offset + 20, true)
    const uncompressed = view.getUint32(offset + 24, true)
    const nameLength = view.getUint16(offset + 28, true)
    const extraLength = view.getUint16(offset + 30, true)
    const commentLength = view.getUint16(offset + 32, true)
    const local = view.getUint32(offset + 42, true)
    const name = new TextDecoder().decode(bytes.subarray(offset + 46, offset + 46 + nameLength))
    if (!name.endsWith('/')) candidates.push({ name, method, compressed, uncompressed, local })
    offset += 46 + nameLength + extraLength + commentLength
  }
  const target = candidates.find(entry => expectedName && (entry.name === expectedName || entry.name.endsWith(`/${expectedName}`)))
    || candidates.find(entry => /\.bin$/i.test(entry.name))
    || candidates[0]
  if (!target) throw new Error(t('ZIP 固件包中没有可用文件。', 'The ZIP package contains no usable firmware file.'))
  if (target.local + 30 > bytes.length || view.getUint32(target.local, true) !== 0x04034b50) throw new Error(t('ZIP 固件包格式无效。', 'The ZIP firmware package is invalid.'))
  const localNameLength = view.getUint16(target.local + 26, true)
  const localExtraLength = view.getUint16(target.local + 28, true)
  const start = target.local + 30 + localNameLength + localExtraLength
  const compressed = bytes.slice(start, start + target.compressed)
  if (target.method === 0) return compressed.buffer
  if (target.method !== 8 || typeof DecompressionStream === 'undefined') throw new Error(t('浏览器不支持此 ZIP 压缩格式，请使用 LILYGO Spark。', 'This ZIP compression format is not supported by the browser. Use LILYGO Spark.'))
  const stream = new Blob([compressed]).stream().pipeThrough(new DecompressionStream('deflate-raw'))
  const result = await new Response(stream).arrayBuffer()
  if (target.uncompressed && result.byteLength !== target.uncompressed) throw new Error(t('固件解压后的大小不正确。', 'The extracted firmware size is incorrect.'))
  return result
}

async function getFirmwareBytes(version: FirmwareVersion) {
  // The OSS mirror is usually faster from mainland China. The GitHub URL remains
  // as a fallback for manifests that do not have an OSS copy.
  const urls = [version.oss_url, version.download_url].filter((url, index, all): url is string => Boolean(url) && all.indexOf(url) === index)
  if (urls.length === 0) throw new Error(t('此版本没有下载地址。', 'This version has no download URL.'))
  let lastError: unknown
  for (const url of urls) {
    try {
      let raw = rawCache.get(url)
      if (!raw) {
        const controller = new AbortController()
        const timeout = window.setTimeout(() => controller.abort(), 30000)
        try {
          const response = await fetch(firmwareFetchUrl(url), { signal: controller.signal })
          if (!response.ok) throw new Error(`HTTP ${response.status}`)
          const total = Number(response.headers.get('content-length')) || 0
          if (!response.body) raw = await response.arrayBuffer()
          else {
            const reader = response.body.getReader()
            const chunks: Uint8Array[] = []
            let received = 0
            while (true) {
              const item = await reader.read()
              if (item.done) break
              chunks.push(item.value)
              received += item.value.byteLength
              if (total) setStatus(t(`正在下载固件… ${Math.round(received / total * 100)}%`, `Downloading firmware… ${Math.round(received / total * 100)}%`), Math.round(received / total * 25))
            }
            const merged = new Uint8Array(received)
            let offset = 0
            for (const chunk of chunks) { merged.set(chunk, offset); offset += chunk.byteLength }
            raw = merged.buffer
          }
        } finally {
          window.clearTimeout(timeout)
        }
        rawCache.set(url, raw)
      }
      const signature = new Uint8Array(raw, 0, Math.min(raw.byteLength, 4))
      const isZip = signature[0] === 0x50 && signature[1] === 0x4b && signature[2] === 0x03 && signature[3] === 0x04
      return isZip || /\.zip(?:$|\?)/i.test(url) ? extractZipFirmware(raw, version.filename) : raw
    } catch (error) {
      lastError = error
    }
  }
  const detail = lastError instanceof Error ? lastError.message : t('未知网络错误', 'Unknown network error')
  throw new Error(`${t('固件下载失败', 'Firmware download failed')}: ${detail}`)
}

function firmwareFetchUrl(url: string) {
  if (!/^https:\/\//i.test(url) || !import.meta.env.DEV) return url
  return `/__lilygo_firmware_proxy?url=${encodeURIComponent(url)}`
}

function createTerminal() {
  return { clean() {}, write() {}, writeLine() {} }
}

async function connectDevice() {
  if (connected.value && loader) return
  statusError.value = ''
  try {
    if (!serialSupported.value) throw new Error(t('浏览器不支持 Web Serial API。', 'This browser does not support the Web Serial API.'))
    setStatus(t('正在加载烧录器…', 'Loading flasher…'))
    const esptool = await import('esptool-js')
    const port = await (navigator as any).serial.requestPort()
    transport = new esptool.Transport(port, true)
    loader = new esptool.ESPLoader({ transport, baudrate: 921600, terminal: createTerminal(), debugLogging: false })
    const chip = await loader.main()
    connected.value = true
    setStatus(t(`已连接 ${chip}`, `Connected to ${chip}`), 0)
  } catch (error: any) {
    await disconnectDevice()
    statusError.value = error?.name === 'NotFoundError'
      ? t('已取消设备选择。', 'Device selection was cancelled.')
      : `${t('连接失败', 'Connection failed')}: ${error?.message || error}`
    statusMessage.value = ''
  }
}

async function disconnectDevice() {
  try { if (transport) await transport.disconnect() } catch { /* ignore cleanup errors */ }
  transport = null
  loader = null
  connected.value = false
}

async function flashSelected() {
  if (!selectedVersion.value) return
  statusError.value = ''
  busy.value = true
  flashing.value = true
  try {
    if (!connected.value || !loader) {
      await connectDevice()
      if (!loader) throw new Error(t('没有连接到设备。', 'No device is connected.'))
    }
    setStatus(t('正在下载固件…', 'Downloading firmware…'), 0)
    const firmware = await getFirmwareBytes(selectedVersion.value)
    const expected = selectedVersion.value.sha256?.toLowerCase()
    // GitHub branch URLs can change after Spark publishes its manifest. Only
    // enforce the digest when the advertised payload size also matches.
    if (expected && selectedVersion.value.size === firmware.byteLength && typeof crypto !== 'undefined' && crypto.subtle) {
      const digest = await crypto.subtle.digest('SHA-256', firmware)
      const actual = Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, '0')).join('')
      if (actual !== expected) throw new Error(t('SHA-256 校验失败，已停止烧录。', 'SHA-256 verification failed. Flashing was stopped.'))
    }
    setStatus(t('正在写入 Flash…', 'Writing to flash…'), 25)
    const address = selectedVersion.value.flash_address ? Number.parseInt(selectedVersion.value.flash_address, 0) : 0
    const data = byteString(firmware)
    await loader.writeFlash({
      fileArray: [{ address: Number.isFinite(address) ? address : 0, data }],
      flashMode: 'keep',
      flashFreq: 'keep',
      flashSize: 'keep',
      eraseAll: false,
      compress: true,
      reportProgress: (_file: number, written: number, total: number) => {
        const percent = total ? Math.round(written / total * 75) + 25 : 25
        setStatus(t(`正在写入 Flash… ${Math.min(percent, 100)}%`, `Writing to flash… ${Math.min(percent, 100)}%`), Math.min(percent, 100))
      },
    })
    setStatus(t('烧录完成，请按 RST 重启设备。', 'Flashing complete. Press RST to restart the device.'), 100)
  } catch (error: any) {
    statusError.value = `${t('烧录失败', 'Flashing failed')}: ${error?.message || error}`
    statusMessage.value = ''
  } finally {
    busy.value = false
    flashing.value = false
  }
}

onMounted(loadManifest)
onBeforeUnmount(disconnectDevice)
</script>

<style scoped>
.pff-card { margin: 1.5rem 0 2rem; border: 1px solid var(--vp-c-divider); border-radius: 14px; overflow: hidden; background: var(--vp-c-bg-soft); }
.pff-header { display: flex; align-items: flex-start; justify-content: space-between; gap: 1rem; padding: 1.1rem 1.25rem; background: linear-gradient(135deg, rgba(16,185,129,.11), rgba(59,130,246,.07)); }
.pff-kicker { color: #059669; font-size: .72rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
.pff-title { margin: .18rem 0 .15rem; border: 0; color: var(--vp-c-text-1); font-size: 1.1rem; line-height: 1.35; }
.pff-subtitle { margin: 0; color: var(--vp-c-text-2); font-size: .86rem; }
.pff-product-id { margin-left: .5rem; color: var(--vp-c-text-3); font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: .72rem; }
.pff-spark-link { flex: none; color: #059669; font-size: .82rem; text-decoration: none; }
.pff-spark-link:hover { text-decoration: underline; }
.pff-body, .pff-message { padding: 1rem 1.25rem 1.15rem; }
.pff-message { color: var(--vp-c-text-2); font-size: .9rem; }
.pff-message a { margin-left: .4rem; color: var(--vp-c-brand-1); }
.pff-error, .pff-status-error { color: var(--vp-c-danger-1, #dc2626); }
.pff-fields { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, .7fr); gap: .8rem; }
.pff-field { display: grid; gap: .35rem; color: var(--vp-c-text-2); font-size: .78rem; font-weight: 600; }
.pff-field select { min-width: 0; border: 1px solid var(--vp-c-divider); border-radius: 8px; background: var(--vp-c-bg); color: var(--vp-c-text-1); padding: .58rem .65rem; font: inherit; font-weight: 400; }
.pff-details { margin-top: .8rem; padding: .75rem .85rem; border: 1px solid var(--vp-c-divider); border-radius: 9px; background: var(--vp-c-bg); }
.pff-detail-main { display: flex; flex-wrap: wrap; gap: .45rem .8rem; align-items: baseline; color: var(--vp-c-text-1); }
.pff-detail-main span { color: var(--vp-c-text-2); font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: .74rem; overflow-wrap: anywhere; }
.pff-detail-meta { display: flex; flex-wrap: wrap; gap: .35rem .8rem; margin-top: .4rem; color: var(--vp-c-text-3); font-size: .73rem; }
.pff-description { margin: .55rem 0 0; color: var(--vp-c-text-2); font-size: .82rem; }
.pff-notice { margin-top: .8rem; padding: .65rem .8rem; border-radius: 8px; background: rgba(245,158,11,.12); color: var(--vp-c-text-2); font-size: .8rem; }
.pff-actions { display: flex; flex-wrap: wrap; gap: .55rem; margin-top: 1rem; }
.pff-button { border: 1px solid transparent; border-radius: 8px; padding: .58rem .9rem; font-size: .82rem; font-weight: 600; line-height: 1.2; cursor: pointer; text-decoration: none; transition: opacity .15s, background .15s; }
.pff-button:disabled { cursor: not-allowed; opacity: .5; }
.pff-button-primary { background: #059669; color: #fff; }
.pff-button-primary:hover:not(:disabled) { background: #047857; }
.pff-button-secondary { border-color: rgba(5,150,105,.35); background: transparent; color: #059669; }
.pff-button-secondary:hover:not(:disabled) { background: rgba(16,185,129,.1); }
.pff-button-quiet { border-color: var(--vp-c-divider); background: transparent; color: var(--vp-c-text-2); }
.pff-status { display: grid; gap: .45rem; margin-top: .85rem; color: var(--vp-c-text-2); font-size: .78rem; }
.pff-progress-track { height: 6px; overflow: hidden; border-radius: 99px; background: var(--vp-c-divider); }
.pff-progress-bar { height: 100%; border-radius: inherit; background: #10b981; transition: width .2s ease; }
.pff-status-error { margin: .75rem 0 0; font-size: .8rem; }
.pff-footer { display: flex; flex-wrap: wrap; gap: .5rem 1rem; padding: .6rem 1.25rem; border-top: 1px solid var(--vp-c-divider); color: var(--vp-c-text-3); font-size: .7rem; }
@media (max-width: 640px) { .pff-header { display: block; } .pff-spark-link { display: inline-block; margin-top: .6rem; } .pff-fields { grid-template-columns: 1fr; } .pff-button { flex: 1 1 auto; text-align: center; } }
</style>
