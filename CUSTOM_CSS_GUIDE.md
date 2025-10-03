# Custom Theme CSS Guide

## Using Textual CSS Variables for Easy Customization

The `compound_widgets_custom.tcss` file uses Textual CSS variables to make theme customization super easy. Just change the variable values at the top and your changes cascade throughout all widgets!

## Textual Variable Syntax

Textual uses a simple variable system:
- **Define**: `$variable-name: value;`
- **Use**: `property: $variable-name;`

No `:root` section needed - just define variables at the top of the file!

## Quick Start

1. **Use the custom CSS in your app:**
   ```python
   class MyApp(App):
       CSS_PATH = "compound_widgets_custom.tcss"
   ```

2. **Open `compound_widgets_custom.tcss` and edit the variables at the top**

3. **Run your app to see the changes!**

## Available Variables

### Border Colors
```css
$border-default: #60a5fa;      /* Blue - default border for editable widgets */
$border-focus: #60a5fa;        /* Blue - focused state */
$border-valid: #10b981;        /* Green - valid state */
$border-invalid: #ef4444;      /* Red - invalid state */
$border-readonly: #d1d5db;     /* Light grey - read-only widgets */
```

### Background Colors
```css
$bg-transparent: transparent;
$bg-primary: #60a5fa;         /* Blue - primary buttons */
$bg-secondary: #6b7280;       /* Grey - secondary buttons */
```

### Text Colors
```css
$text-primary: white;
$text-label: white;
$text-placeholder: #9ca3af;
```

### Section Headers
```css
$header-color: #fb923c;       /* Orange - section headers */
$header-bg: transparent;
```

### Widget Dimensions
```css
$widget-height: 3;
$widget-margin: 0 0 1 0;
$widget-padding: 0;
$input-padding: 0 1;
```

### Switch Colors
```css
$switch-off-bg: #6b7280;      /* Grey - switch OFF */
$switch-on-bg: #10b981;       /* Green - switch ON */
$switch-off-fg: white;
$switch-on-fg: white;
```

## Customization Examples

### Example 1: Magenta Read-Only Borders
Want magenta borders on read-only fields?

**Change:**
```css
$border-readonly: #d1d5db;  →  $border-readonly: magenta;
```

**Result:** All LabeledReadOnly widgets now have magenta borders!

### Example 2: Purple Theme
Want a purple theme instead of blue?

**Change:**
```css
$border-default: #60a5fa;  →  $border-default: #a855f7;
$border-focus: #60a5fa;    →  $border-focus: #a855f7;
$bg-primary: #60a5fa;      →  $bg-primary: #a855f7;
```

**Result:** All widgets and buttons now use purple!

### Example 3: Orange Invalid State
Want orange for errors instead of red?

**Change:**
```css
$border-invalid: #ef4444;  →  $border-invalid: #ff6600;
```

**Result:** All invalid fields show orange borders!

### Example 4: Dark Switch Colors
Want darker switches?

**Change:**
```css
$switch-off-bg: #6b7280;   →  $switch-off-bg: #1f2937;
$switch-on-bg: #10b981;    →  $switch-on-bg: #3b82f6;
```

**Result:** Switches now have dark grey (OFF) and blue (ON) states!

### Example 5: Yellow Section Headers
Want yellow headers instead of orange?

**Change:**
```css
$header-color: #fb923c;  →  $header-color: #fbbf24;
```

**Result:** All section headers are now yellow!

### Example 6: Larger Widgets
Want taller input fields?

**Change:**
```css
$widget-height: 3;  →  $widget-height: 5;
```

**Result:** All widgets are now taller!

## Running the Demo

Test the custom CSS with the included demo:

```bash
python 04-custom-theme-demo.py
```

Then edit `compound_widgets_custom.tcss` while the app is running and restart to see your changes!

## How It Works

CSS variables use the `$variable-name` syntax and cascade throughout the stylesheet. When you change a variable value at the top, every place that uses that variable automatically updates.

**Before (hardcoded):**
```css
LabeledInput {
    border: solid #60a5fa;  /* Have to change in multiple places */
}
```

**After (with variables):**
```css
LabeledInput {
    border: solid $border-default;  /* Change once at the top! */
}
```

## Benefits

✅ **Change Once, Update Everywhere** - Edit one variable, all widgets update  
✅ **Easy Theme Switching** - Save different :root sections for different themes  
✅ **No Code Changes** - Just edit CSS, no Python changes needed  
✅ **Consistent Design** - All widgets use the same color palette  
✅ **Quick Prototyping** - Try different colors instantly  

## Tips

1. **Keep Original**: Keep `compound_widgets.tcss` as your backup
2. **Comment Your Changes**: Add comments when you customize
3. **Save Themes**: Save different `:root` sections for different themes
4. **Test Thoroughly**: Check all widgets after changing variables
5. **Use Color Names**: Use hex codes OR names like `magenta`, `purple`, `orange`

## Color Reference

Common color names you can use:
- `magenta`, `purple`, `blue`, `cyan`, `green`, `yellow`, `orange`, `red`
- Or use hex codes: `#ff00ff`, `#a855f7`, `#60a5fa`, etc.

Enjoy customizing your compound widgets! 🎨
