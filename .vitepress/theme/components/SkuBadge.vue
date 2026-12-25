<template>
  <div class="sku-badge-wrap">
    <button
      type="button"
      class="sku-badge"
      :class="{ 'is-copied': copied, 'is-unavailable': unavailable }"
      :disabled="unavailable"
      :aria-label="unavailable ? unavailableLabel : `${label} ${sku}`"
      :title="unavailable ? unavailableLabel : copyHint"
      @click="copySku"
    >
      <span class="sku-prefix">{{ label }}</span>
      <span class="sku-value">{{ unavailable ? unavailableText : sku }}</span>
      <span v-if="copied" class="sku-feedback" aria-live="polite">{{ copiedText }}</span>
    </button>
  </div>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { useData } from 'vitepress'

const props = defineProps<{ sku: string }>()

const copied = ref(false)
const { localeIndex } = useData()
const isChinese = computed(() => localeIndex.value === 'zh')
const label = 'SKU:'
const unavailable = computed(() => !props.sku || props.sku === 'N/A')
const copiedText = computed(() => isChinese.value ? '已复制' : 'Copied')
const copyHint = computed(() => isChinese.value ? '点击复制 SKU' : 'Click to copy SKU')
const unavailableText = computed(() => isChinese.value ? '未公开' : 'Unavailable')
const unavailableLabel = computed(() => isChinese.value ? 'SKU 未公开' : 'SKU unavailable')

async function copySku() {
  if (unavailable.value) return

  try {
    if (navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(props.sku)
    } else {
      const textarea = document.createElement('textarea')
      textarea.value = props.sku
      textarea.setAttribute('readonly', '')
      textarea.style.position = 'fixed'
      textarea.style.opacity = '0'
      document.body.appendChild(textarea)
      textarea.select()
      document.execCommand('copy')
      document.body.removeChild(textarea)
    }
    copied.value = true
    window.setTimeout(() => { copied.value = false }, 1600)
  } catch {
    // Clipboard access can be blocked by browser permissions. The badge remains usable.
  }
}
</script>

<style scoped>
.sku-badge-wrap {
  display: inline-block;
  margin: 0.5rem 0.75rem 1.5rem 0.25rem;
  vertical-align: top;
}

.sku-badge {
  display: inline-flex;
  align-items: center;
  gap: 0;
  min-height: 2.25rem;
  padding: 0.3rem 0.75rem;
  border: 1px solid transparent;
  border-radius: 0.35rem;
  background: var(--vp-c-brand-soft);
  color: var(--vp-c-brand-1);
  font: inherit;
  font-size: 1.05rem;
  line-height: 1.35;
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease, transform 0.15s ease;
}

.sku-badge:hover:not(:disabled),
.sku-badge:focus-visible:not(:disabled) {
  border-color: var(--vp-c-brand-2);
  background: var(--vp-c-brand-soft);
  outline: none;
}

.sku-badge:active:not(:disabled) {
  transform: translateY(1px);
}

.sku-badge.is-copied {
  border-color: var(--vp-c-brand-2);
  background: var(--vp-c-brand-soft);
}

.sku-badge.is-unavailable {
  color: var(--vp-c-text-3);
  background: var(--vp-c-bg-soft);
  cursor: default;
}

.sku-prefix {
  font-weight: 500;
}

.sku-value {
  font-weight: 600;
  letter-spacing: 0.01em;
}

.sku-feedback {
  margin-left: 0.45rem;
  font-size: 0.78em;
  font-weight: 500;
}

@media (max-width: 640px) {
  .sku-badge {
    font-size: 0.95rem;
  }
}
</style>
