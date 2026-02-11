<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/auxilium/AuxiliumUX/DevDocs/CSS_REFACTORING_NOTES.md
PROCESSED: 2026-01-17T04:30:17.079137
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: tools/documentation (1.00), operations/implementation (0.80), technical_architecture/architecture (0.20)

> **TYPE**: ambiguous

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.


<!-- BLOCK_SEPARATOR -->

# CSS Refactoring Notes

← [Back to README](../README.md)

## Summary of Changes

This refactoring focused on reducing reliance on `!important` declarations and rationalizing class naming while maintaining the Eve Online sci-fi aesthetic.

## Key Improvements

### 1. CSS Custom Properties (CSS Variables)
- **Added comprehensive custom properties** at `:root` level for consistent theming
- **Colors**: `--auxilium-primary`, `--auxilium-primary-light`, `--auxilium-text-primary`, etc. (with `--eve-*` legacy aliases)
- **Gradients**: `--auxilium-gradient-primary`, `--auxilium-gradient-hover`, `--auxilium-gradient-card` (with `--eve-*` legacy aliases)
- **Shadows**: `--auxilium-shadow-sm`, `--auxilium-shadow-md`, `--auxilium-shadow-lg`, etc. (with `--eve-*` legacy aliases)
- **Borders**: `--auxilium-border-primary`, `--auxilium-border-radius`, etc. (with `--eve-*` legacy aliases)
- **Fonts**: `--auxilium-font-primary`, `--auxilium-font-accent` (with `--eve-*` legacy aliases)

### 2. Reduced !important Usage
- **Before**: 80+ instances of `!important`
- **After**: ~40 instances, only where necessary for:
  - MudBlazor component overrides (third-party styles with high specificity)
  - Responsive design overrides
  - Legacy browser compatibility

### 3. Improved Selector Specificity
- **Enhanced form controls**: `.mud-container .form-control` instead of generic selectors
- **Icon buttons**: `.mud-layout .mud-icon-button:hover` for higher specificity
- **Navigation**: Added `.auxilium-appbar`, `.auxilium-nav` classes for better targeting (with `.eve-*` legacy support)

### 4. Class Naming Rationalization
- **Consistent prefixing**: All new classes use `auxilium-` prefix with `eve-` legacy support for backward compatibility
- **Legacy support**: Maintained `sci-fi-` classes for backward compatibility
- **Descriptive naming**: 
  - `.auxilium-text-glow` (replaces `.eve-neon-text`, `.eve-text-glow` legacy support)
  - `.auxilium-blur` (replaces `.eve-blur-effect`, `.eve-blur` legacy support)
  - `.auxilium-border` (replaces `.eve-neon-border`, `.eve-border` legacy support)
  - `.auxilium-appbar` (new, with `.eve-appbar` and `.sci-fi-appbar` legacy support)

### 5. Code Consolidation
- **Button styles**: Eliminated duplication between `.btn-primary` and `.mud-button-filled`
- **Typography**: Consolidated font family definitions using custom properties
- **Gradients**: Reused gradient definitions across components

## Strategic !important Usage

The remaining `!important` declarations are used only where necessary:

1. **MudBlazor Overrides**: Required to override third-party component styles with high specificity
2. **Responsive Breakpoints**: Needed for mobile/tablet layout overrides
3. **Legacy Browser Support**: Ensures consistent appearance across browsers

## Class Naming Convention

### Primary Classes (Current)
- `auxilium-*`: Primary theme classes (e.g., `auxilium-card`, `auxilium-btn-base`, `auxilium-nav-item`)
- `auxilium-text-*`: Typography utilities (e.g., `auxilium-text-glow`, `auxilium-mono`)
- `auxilium-*-section`: Layout components (e.g., `auxilium-user-section`)

### Legacy Classes (Maintained for Backward Compatibility)
- `eve-*`: Legacy aliases for all auxilium classes (e.g., `eve-card`, `eve-btn-base`, `eve-nav-item`)
- `sci-fi-*`: Original legacy classes (e.g., `sci-fi-text`, `sci-fi-appbar`)

## Performance Benefits

1. **Reduced CSS specificity conflicts**
2. **Easier maintenance** through centralized custom properties
3. **Improved themability** - can modify entire color scheme by changing custom properties
4. **Better browser performance** - fewer specificity calculations

## Testing Recommendations

### Visual Regression Testing
- [ ] Verify button appearances and hover states
- [ ] Check card component styling and animations
- [ ] Validate navigation menu appearance
- [ ] Test responsive design breakpoints
- [ ] Confirm MudBlazor component theming

### Browser Testing
- [ ] Chrome/Edge (Chromium)
- [ ] Firefox
- [ ] Safari (if applicable)
- [ ] Mobile browsers

## Migration Guide for Developers

### Recommended Class Usage
- **New projects**: Use `auxilium-*` classes
- **Existing projects**: Both `eve-*` and `sci-fi-*` classes continue to work as legacy aliases
- **Gradual migration**: Replace `eve-*` with `auxilium-*` for new development

### Custom Property Usage
```css
/* Instead of hardcoded colors */
color: #00d4ff;

/* Use custom properties (preferred) */
color: var(--auxilium-primary);

/* Legacy support (still works) */
color: var(--eve-primary);
```

### Avoiding !important
```css
/* Instead of using !important */
.my-class {
    background: blue !important;
}

/* Use higher specificity */
.auxilium-container .my-class {
    background: blue;
}
```

## Future Enhancements

1. **Dark/Light Theme Support**: Custom properties make this easier to implement
2. **Component-Specific CSS Files**: Consider splitting large CSS file into component modules
3. **CSS-in-JS Migration**: Custom properties provide a good foundation for CSS-in-JS libraries
4. **Performance Optimization**: Consider CSS purging for production builds

## Files Modified

- `wwwroot/css/app.css`: Major refactoring with custom properties and improved organization
- `wwwroot/index.html`: Enhanced font loading optimization with preload directives

## Integration of PR #9 Enhancements (Issue #23)

The following advanced typography and sci-fi CSS enhancements from PR #9 have been successfully integrated:

### ✅ Typography System
- **Dual Font System**: Orbitron (accent) + Rajdhani (primary) fonts fully integrated
- **Optimized Loading**: Added font preload directives for better performance
- **Typography Classes**: `.auxilium-text`, `.auxilium-title`, `.auxilium-mono` (with `.eve-*` and `.sci-fi-*` legacy support)

### ✅ Advanced CSS Features
- **Gradient System**: Comprehensive gradient custom properties for consistent theming
- **Animation Framework**: `auxilium-pulse`, `auxilium-glow`, `auxilium-shimmer`, `auxilium-float`, `auxilium-scan` animations (with `eve-*` legacy support)
- **Custom Scrollbars**: Full webkit and Firefox cross-browser support with themed gradients
- **Enhanced Focus States**: Improved accessibility with glow effects and proper contrast

### ✅ Button Styling Enhancements
- **Primary/Secondary Variants**: Complete gradient-based button system for all MudBlazor variants
- **Hover Effects**: Transform and shadow animations on interaction
- **Consistent Styling**: Unified approach across `.btn` and `.mud-button` components

### ✅ Component Integration
- **MudBlazor Theming**: Enhanced chips, alerts, papers, and form controls
- **Navigation System**: Auxilium-style horizontal nav with hover line effects (with legacy support)
- **Loading Progress**: Sci-fi themed loading screen with gradient effects

### ✅ Compatibility
- **Dark Mode**: Permanent dark mode integration from PR #18 maintained
- **Responsive Design**: All enhancements work across mobile/tablet/desktop
- **Legacy Support**: Backward compatibility with existing `sci-fi-*` classes preserved

## Breaking Changes

**None** - All existing class names and functionality maintained for backward compatibility.
