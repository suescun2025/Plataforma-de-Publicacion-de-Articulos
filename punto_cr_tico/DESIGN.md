---
name: Punto Crítico
colors:
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#45464d'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#76777d'
  outline-variant: '#c6c6cd'
  surface-tint: '#565e74'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#131b2e'
  on-primary-container: '#7c839b'
  inverse-primary: '#bec6e0'
  secondary: '#b90538'
  on-secondary: '#ffffff'
  secondary-container: '#dc2c4f'
  on-secondary-container: '#fffbff'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#0b1c30'
  on-tertiary-container: '#75859d'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dae2fd'
  primary-fixed-dim: '#bec6e0'
  on-primary-fixed: '#131b2e'
  on-primary-fixed-variant: '#3f465c'
  secondary-fixed: '#ffdadb'
  secondary-fixed-dim: '#ffb2b7'
  on-secondary-fixed: '#40000d'
  on-secondary-fixed-variant: '#92002a'
  tertiary-fixed: '#d3e4fe'
  tertiary-fixed-dim: '#b7c8e1'
  on-tertiary-fixed: '#0b1c30'
  on-tertiary-fixed-variant: '#38485d'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display-lg:
    fontFamily: Source Serif 4
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Source Serif 4
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Source Serif 4
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
  headline-md-mobile:
    fontFamily: Source Serif 4
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Source Serif 4
    fontSize: 20px
    fontWeight: '400'
    lineHeight: 32px
  body-md:
    fontFamily: Source Serif 4
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  ui-label-lg:
    fontFamily: Hanken Grotesk
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 24px
    letterSpacing: 0.01em
  ui-label-md:
    fontFamily: Hanken Grotesk
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
  ui-caption:
    fontFamily: Hanken Grotesk
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  container-max: 1280px
  content-max: 720px
  gutter: 24px
  margin-mobile: 16px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 32px
---

## Brand & Style
The design system for this editorial platform is built upon the pillars of intellectual authority and modern clarity. It targets a discerning audience of journalists, academics, and engaged readers who value long-form content and collaborative discourse.

The visual style is **Corporate Modern with Editorial Flair**, blending the systematic efficiency of a SaaS product with the timeless elegance of high-end journalism. The interface remains quiet and unobtrusive to ensure that the written word remains the primary focus. It evokes an emotional response of trust, focus, and intellectual rigor, mirroring the experience of reading a premium physical journal in a digital environment.

## Colors
The palette is anchored by **Midnight Blue** (#0F172A), used for primary text and brand-heavy elements to establish authority. The **Coral** (#F43F5E) serves as a strategic accent for calls to action, notifications, and interactive highlights, providing a warm contrast to the cooler base.

**Sophisticated Grays** are utilized for secondary information and UI scaffolding, while the background uses a slightly off-white neutral to reduce eye strain during long reading sessions. 

- **Primary:** Midnight Blue — High-level hierarchy and branding.
- **Action:** Coral — Primary buttons, links, and active states.
- **Secondary:** Slate Gray — Supporting text and icons.
- **Surface:** Ghost White — Soft background for the canvas.

## Typography
This design system employs a dual-typeface strategy to balance editorial immersion with functional navigation. 

**Source Serif 4** is the workhorse for all content-heavy areas. It provides a traditional, authoritative feel that excels in legibility for long-form articles. Headlines use tighter tracking and heavier weights to command attention.

**Hanken Grotesk** is used for the "system" layer: navigation, buttons, metadata, and sidebars. Its clean, sharp geometry provides a functional counterpoint to the serif body text, making the interface feel modern and high-tech.

## Layout & Spacing
The layout follows a **Fixed Grid** philosophy for desktop to maintain optimal line lengths for reading. While the site container spans up to 1280px, the article content is strictly constrained to a **720px center column** to ensure a comfortable 65-75 characters per line.

- **Desktop:** 12-column grid with 24px gutters. Article text occupies the center 6-8 columns.
- **Tablet:** 8-column grid with 20px gutters. 
- **Mobile:** Single column with 16px side margins. 

Vertical rhythm is strictly maintained using multiples of 4px. Large whitespace gaps (32px+) are encouraged between sections to allow ideas to breathe, mimicking the margins of a printed magazine.

## Elevation & Depth
Depth is communicated through **Tonal Layering** and **Minimalist Shadows**. 

The design avoids heavy shadows in favor of subtle contrast. The primary background is the lowest layer. Cards and modals sit on a "Level 1" surface with a very soft, diffused ambient shadow (0px 4px 20px rgba(15, 23, 42, 0.05)). 

For the collaborative features, we use **Low-contrast outlines** (1px solid #E2E8F0) to delineate sidebars and comment threads without breaking the flow of the page. This keeps the interface flat and professional rather than "bubbly" or overly digital.

## Shapes
The shape language is **Soft and Precise**. A 4px (0.25rem) base radius is applied to buttons, input fields, and small UI components. This subtle rounding removes the harshness of 90-degree angles while maintaining a disciplined, architectural feel. 

Large containers like image headers or featured cards use 8px (0.5rem) to feel slightly more approachable, but the design never ventures into "playful" or overly rounded territory.

## Components

### Buttons
- **Primary:** Solid Midnight Blue with white Hanken Grotesk text. 4px border radius.
- **CTA:** Solid Coral for "Subscribe" or "Publish." Use sparingly to maintain impact.
- **Ghost:** Transparent background with Coral or Midnight Blue border and text for secondary actions.

### Cards & Lists
Editorial cards feature a dominant headline in Source Serif 4, followed by a metadata row (author, date) in Hanken Grotesk caps. List items are separated by a light 1px horizontal rule (#F1F5F9).

### Input Fields
Clean, 1px bordered boxes using #CBD5E1. Focus state shifts the border to Midnight Blue with a subtle 2px glow. Labels are Hanken Grotesk, 14px, Semi-bold.

### Collaborative Elements
- **Annotated Text:** Light Coral highlight background with a 10% opacity. 
- **Comment Threads:** Placed in the right margin on desktop, using a smaller Hanken Grotesk size to distinguish "meta-talk" from "content."
- **Badges:** Small, 4px rounded chips for categories (e.g., "Politics," "Culture") using a light gray background and dark gray text.