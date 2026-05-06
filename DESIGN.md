---
name: Harmonic Flow
colors:
  surface: '#f9f9fe'
  surface-dim: '#d9dade'
  surface-bright: '#f9f9fe'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3f8'
  surface-container: '#ededf2'
  surface-container-high: '#e8e8ed'
  surface-container-highest: '#e2e2e7'
  on-surface: '#1a1c1f'
  on-surface-variant: '#494551'
  inverse-surface: '#2e3034'
  inverse-on-surface: '#f0f0f5'
  outline: '#7a7582'
  outline-variant: '#cbc4d2'
  surface-tint: '#6750a4'
  primary: '#4f378a'
  on-primary: '#ffffff'
  primary-container: '#6750a4'
  on-primary-container: '#e0d2ff'
  inverse-primary: '#cfbcff'
  secondary: '#635a76'
  on-secondary: '#ffffff'
  secondary-container: '#eaddff'
  on-secondary-container: '#69607c'
  tertiary: '#633b48'
  on-tertiary: '#ffffff'
  tertiary-container: '#7d5260'
  on-tertiary-container: '#ffcbda'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e9ddff'
  primary-fixed-dim: '#cfbcff'
  on-primary-fixed: '#22005d'
  on-primary-fixed-variant: '#4f378a'
  secondary-fixed: '#eaddff'
  secondary-fixed-dim: '#cdc1e2'
  on-secondary-fixed: '#1f1730'
  on-secondary-fixed-variant: '#4b425d'
  tertiary-fixed: '#ffd9e3'
  tertiary-fixed-dim: '#eeb8c8'
  on-tertiary-fixed: '#31111d'
  on-tertiary-fixed-variant: '#633b48'
  background: '#f9f9fe'
  on-background: '#1a1c1f'
  surface-variant: '#e2e2e7'
typography:
  headline-lg:
    fontFamily: Be Vietnam Pro
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Be Vietnam Pro
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  title-lg:
    fontFamily: Be Vietnam Pro
    fontSize: 20px
    fontWeight: '500'
    lineHeight: 28px
  body-lg:
    fontFamily: Be Vietnam Pro
    fontSize: 17px
    fontWeight: '400'
    lineHeight: 24px
    letterSpacing: -0.01em
  body-md:
    fontFamily: Be Vietnam Pro
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 20px
  label-lg:
    fontFamily: Be Vietnam Pro
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.1px
  label-sm:
    fontFamily: Be Vietnam Pro
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.5px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  grid_margin: 16px
  gutter: 16px
  bubble_gap: 8px
  bubble_padding_h: 16px
  bubble_padding_v: 10px
  chip_gap: 12px
  section_padding: 24px
---

## Brand & Style

The design system is centered on a "Sophisticated Utility" aesthetic, designed specifically for a mobile-first music discovery experience. It merges the high-clarity, content-first philosophy of Apple’s Human Interface Guidelines with the structural rigor and tactile depth of Material Design 3. 

The brand personality is knowledgeable, rhythmic, and dependable. It avoids visual clutter to allow album art and musical recommendations to take center stage. The emotional response is one of calm focus and effortless exploration, achieved through a "Modern Corporate" style that utilizes expansive white space, precise typography, and intentional use of the core violet brand color to signify intelligence and creativity.

## Colors

The palette is anchored by **Deep Violet (#6750A4)**, used strategically for primary actions, active states, and brand-heavy components like the chatbot's identity. The secondary palette introduces **Soft Neutral Surfaces** to provide a gentle backdrop for conversation threads.

- **Primary:** Reserved for the "source of truth"—the chatbot's messages and primary action buttons.
- **Secondary/Surface Tint:** Used for container backgrounds to differentiate between user input and system responses.
- **Background:** A clean, absolute white (#FFFFFF) ensures maximum readability and a premium "Apple-esque" feel.
- **Neutrals:** Soft greys are utilized for secondary text and decorative dividers to maintain high contrast without visual harshness.

## Typography

This design system utilizes **Be Vietnam Pro** for its contemporary, friendly, and rhythmic character, echoing the clarity of San Francisco while offering a more distinctive personality for a music product.

Following MD3 logic, headings use heavier weights (Semi-Bold to Bold) to establish a clear hierarchy during music discovery. Body text adheres to Apple’s sizing standards (17pt for primary body) to ensure optimal legibility on mobile devices. Use tighter letter spacing on larger headlines to create a sophisticated, editorial appearance.

## Layout & Spacing

The layout follows a fluid 4-column mobile grid with **16dp gutters** and margins. The spacing rhythm is strictly 8dp-based to maintain vertical harmony.

- **Conversation Flow:** Message bubbles are separated by an 8dp vertical gap.
- **Internal Padding:** Chat bubbles utilize a spacious 16dp horizontal and 10dp vertical padding to ensure text doesn't feel cramped, prioritizing "deference" to the content.
- **Input Area:** The bottom input bar remains fixed with 16dp horizontal padding and a 12dp vertical offset from the home indicator.

## Elevation & Depth

Visual hierarchy is conveyed through a mix of **Tonal Layers** and **Ambient Shadows**. 

1.  **Level 0 (Base):** The main chat background is flat white.
2.  **Level 1 (Surface):** The header and bottom input bar use a subtle surface elevation with a very soft, diffused shadow (Blur: 8px, Y: 2px, Opacity: 4% Black) to suggest they float above the scrollable content.
3.  **Level 2 (Interaction):** Suggestion chips and active cards use a slight tonal lift rather than a heavy shadow, utilizing the Secondary color (#EADDFF) to indicate interactability.
4.  **Glassmorphism:** The header utilizes a background blur (Apple style) when content scrolls beneath it, maintaining context and depth.

## Shapes

The shape language is consistently "Rounded" to evoke friendliness and modern comfort.

- **Message Bubbles:** Use a 16px (1rem) corner radius. Tailor the radius of the "origin" corner to 4px to indicate the speaker.
- **Input Fields & Chips:** Fully pill-shaped (rounded-full) to distinguish interactive elements from informational message bubbles.
- **Album Art/Cards:** Use a 12px radius to align with standard mobile OS media player patterns.

## Components

### Message Bubbles
- **System:** Deep Violet (#6750A4) background with White text.
- **User:** Soft Neutral (#F4F4F9) background with Dark Grey (#49454F) text.
- **Alignment:** System bubbles are leading-aligned; User bubbles are trailing-aligned.

### Suggestion Chips
MD3-style horizontal scrolling chips. They feature a 1px border in a light violet tint and use `label-lg` typography. When tapped, they fill with the secondary color.

### Elevated Headers
The top navigation bar is a "Surface Header." It contains the chatbot name in `title-lg` and is elevated with a 0.5px subtle bottom stroke and a backdrop blur effect.

### Input Bar
A rounded container that houses a text area and a circular "send" button. The send button is consistently Deep Violet with a white icon.

### Music Cards
Rich media cards that appear in the chat flow. They should include high-quality album art with a 12px corner radius, a primary title (`body-lg` bold), and a secondary artist name (`body-md`).