<script setup>
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { deckBrand } from './deck-brand'

const { $frontmatter, $page, $nav } = useSlideContext()
const mode = computed(() => $frontmatter.frame ?? 'footer')
const showLogos = computed(() => ['bar', 'footer', 'footer-top-count'].includes(mode.value))
const showCount = computed(() => mode.value !== 'none' && !$frontmatter.hidePageNumber)
const countAtTop = computed(() => ['bar', 'footer-top-count', 'count'].includes(mode.value))
</script>

<template>
  <div v-if="mode !== 'none'" class="deck-frame" :class="'deck-frame--' + mode">
    <div v-if="mode === 'bar'" class="deck-frame__bar" aria-hidden="true" />
    <div
      v-if="showLogos && (deckBrand.label || deckBrand.logos.length)"
      class="deck-frame__identity"
    >
      <span v-if="deckBrand.label">{{ deckBrand.label }}</span>
      <img v-for="logo in deckBrand.logos" :key="logo.src" :src="logo.src" :alt="logo.alt">
    </div>
    <span
      v-if="showCount"
      class="deck-frame__count"
      :class="{ 'deck-frame__count--top': countAtTop }"
      :aria-label="'Slide ' + $page + ' of ' + $nav.total"
    >{{ $page }} / {{ $nav.total }}</span>
  </div>
</template>
