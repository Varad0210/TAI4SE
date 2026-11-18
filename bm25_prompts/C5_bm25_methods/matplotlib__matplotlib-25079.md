# matplotlib__matplotlib-25079 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `lib/matplotlib/colors.py` |
| Gold in BM25 view | ✅ #37 of 42 files |
| View tokens | 1862 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `matplotlib/cm.py`, `matplotlib/artist.py`, `matplotlib/figure.py` (+7) |
| SWE-agent `none` | ❌ | submitted | 10 | `lib/matplotlib/colorbar.py` |
| SWE-agent `mask` | ❌ | submitted | 8 | `lib/matplotlib/colorbar.py` |
| SWE-agent `custom` | ❌ | submitted | 10 | `lib/matplotlib/colorbar.py` |

## Issue

````text
[Bug]: Setting norm with existing colorbar fails with 3.6.3
### Bug summary

Setting the norm to a `LogNorm` after the colorbar has been created (e.g. in interactive code) fails with an `Invalid vmin` value in matplotlib 3.6.3.

The same code worked in previous matplotlib versions.

Not that vmin and vmax are explicitly set to values valid for `LogNorm` and no negative values (or values == 0) exist in the input data.

### Code for reproduction

```python
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import numpy as np

# create some random data to fill a 2d plot
rng = np.random.default_rng(0)
img = rng.uniform(1, 5, (25, 25))

# plot it
fig, ax = plt.subplots(layout="constrained")
plot = ax.pcolormesh(img)
cbar = fig.colorbar(plot, ax=ax)

vmin = 1
vmax = 5

plt.ion()
fig.show()
plt.pause(0.5)

plot.norm = LogNorm(vmin, vmax)
plot.autoscale()
plt.pause(0.5)
```


### Actual outcome

```
Traceback (most recent call last):
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/backends/backend_qt.py", line 454, in _draw_idle
    self.draw()
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/backends/backend_agg.py", line 405, in draw
    self.figure.draw(self.renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/artist.py", line 74, in draw_wrapper
    result = draw(artist, renderer, *args, **kwargs)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/figure.py", line 3082, in draw
    mimage._draw_list_compositing_images(
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/image.py", line 131, in _draw_list_compositing_images
    a.draw(renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/axes/_base.py", line 3100, in draw
    mimage._draw_list_compositing_images(
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/image.py", line 131, in _draw_list_compositing_images
    a.draw(renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/collections.py", line 2148, in draw
    self.update_scalarmappable()
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/collections.py", line 891, in update_scalarmappable
    self._mapped_colors = self.to_rgba(self._A, self._alpha)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/cm.py", line 511, in to_rgba
    x = self.norm(x)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/colors.py", line 1694, in __call__
    raise ValueError("Invalid vmin or vmax")
ValueError: Invalid vmin or vmax
```

### Expected outcome

Works, colorbar and mappable are updated with new norm.

### Additional information

_No response_

### Operating system

Linux

### Matplotlib Version

3.6.3 (works with 3.6.2)

### Matplotlib Backend

Multpiple backends tested, same error in all (Qt5Agg, TkAgg, agg, ...)

### Python version

3.9.15

### Jupyter version

not in jupyter

### Installation

conda

````

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] lib/matplotlib/artist.py
  L1757 setp(obj, *args, file=None, **kwargs)
  L24 _prevent_rasterization(draw)
  L88 _finalize_rasterization(draw)
  L45 allow_rasterization(draw)
  L988 Artist.draw(self, renderer)
  L1319 Artist.format_cursor_data(self, data)
[#2] lib/matplotlib/backends/_backend_tk.py
  L790 NavigationToolbar2Tk._Button(self, text, image_file, toggle, command)
[#3] lib/matplotlib/figure.py
  L2300 SubFigure.draw(self, renderer)
  L3101 Figure.draw(self, renderer)
  L2880 Figure.figimage(self, X, xo=0, yo=0, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, origin=None, resize=False, **kwargs)
  L992 FigureBase.legend(self, *args, **kwargs)
  L3140 Figure.draw_artist(self, a)
[#4] lib/matplotlib/cm.py
  L405 ScalarMappable._scale_norm(self, norm, vmin, vmax)
  L427 ScalarMappable.to_rgba(self, x, alpha=None, bytes=False, norm=True)
  L533 ScalarMappable.get_clim(self)
  L539 ScalarMappable.set_clim(self, vmin=None, vmax=None)
[#5] lib/matplotlib/__init__.py
  L159 _parse_to_version_info(version_str)
  L1281 _init_tests()
  L572 matplotlib_fname()
  L831 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
  L1120 rc_context(rc=None, fname=None)
  L537 get_configdir()
[#6] lib/matplotlib/backends/backend_qt.py
  L429 FigureCanvasQT.draw(self)
  L460 FigureCanvasQT._draw_idle(self)
  L473 FigureCanvasQT.drawRectangle(self, rect)
[#7] lib/matplotlib/backends/backend_macosx.py
  L53 FigureCanvasMac.draw_idle(self)
  L43 FigureCanvasMac.draw(self)
  L136 NavigationToolbar2Mac.prepare_configure_subplots(self)
[#8] lib/matplotlib/backends/backend_pgf.py
  L779 FigureCanvasPgf._print_pgf_to_fh(self, fh, *, bbox_inches_restore=None)
[#9] lib/matplotlib/colorbar.py
  L1118 Colorbar._mesh(self)
  L1320 Colorbar._get_view(self)
  L493 Colorbar.update_normal(self, mappable)
  L1325 Colorbar._set_view(self, view)
  L522 Colorbar.draw_all(self)
  L140 _ColorbarSpine.draw(self, renderer)
[#10] lib/matplotlib/axis.py
  L294 Tick.draw(self, renderer)
[#11] lib/matplotlib/axes/_base.py
  L4560 _draw_rasterized(figure, artists, renderer)
  L3072 _AxesBase.draw_artist(self, a)
[#12] lib/matplotlib/ticker.py
  L2767 LogitLocator.tick_values(self, vmin, vmax)
  L2685 AsinhLocator.tick_values(self, vmin, vmax)
[#13] lib/matplotlib/backends/backend_agg.py
  L444 FigureCanvasAgg.print_raw(self, filename_or_obj)
  L289 RendererAgg.option_image_nocomposite(self)
  L392 FigureCanvasAgg.draw(self)
[#14] lib/matplotlib/backends/backend_pdf.py
  L2156 RendererPdf.draw_gouraud_triangle(self, gc, points, colors, trans)
  L2160 RendererPdf.draw_gouraud_triangles(self, gc, points, colors, trans)
  L2483 GraphicsContextPdf.stroke(self)
  L2009 RendererPdf.draw_image(self, gc, x, y, im, transform=None)
  L2452 RendererPdf._draw_xobject_glyph(self, font, fontsize, glyph_idx, x, y)
[#15] lib/matplotlib/backends/backend_ps.py
  L708 RendererPS.draw_gouraud_triangle(self, gc, points, colors, trans)
[#16] lib/matplotlib/backends/backend_gtk3.py
  L282 FigureCanvasGTK3.draw_idle(self)
  L273 FigureCanvasGTK3.on_draw_event(self, widget, ctx)
  L277 FigureCanvasGTK3.draw(self)
  L238 FigureCanvasGTK3._draw_rubberband(self, rect)
[#17] lib/mpl_toolkits/mplot3d/axes3d.py
  L1802 Axes3D.plot_trisurf(self, *args, color=None, norm=None, vmin=None, vmax=None, lightsource=None, **kwargs)
  L440 Axes3D.draw(self, renderer)
[#18] lib/matplotlib/backend_bases.py
  L736 RendererBase._draw_disabled(self)
  L291 RendererBase.draw_gouraud_triangle(self, gc, points, colors, transform)
  L308 RendererBase.draw_gouraud_triangles(self, gc, triangles_array, colors_array, transform)
  L1572 _get_renderer(figure, print_method=None)
  L1700 FigureCanvasBase._fix_ipython_backend2gui(cls)
[#19] lib/matplotlib/pyplot.py
  L845 _auto_draw_if_interactive(fig, val)
[#20] lib/matplotlib/backend_tools.py
  L570 ToolViewsPositions.update_home_views(self, figure=None)
  L507 ToolViewsPositions.update_view(self)
  L582 ToolViewsPositions.home(self)
  L487 ToolViewsPositions.add_figure(self, figure)
[#21] lib/matplotlib/patches.py
  L583 Patch.draw(self, renderer)
  L533 Patch._draw_paths_with_artist_properties(self, renderer, draw_path_args_list)
  L4354 FancyArrowPatch.draw(self, renderer)
[#22] lib/matplotlib/lines.py
  L1512 _AxLine.draw(self, renderer)
[#23] lib/matplotlib/image.py
  L113 _draw_list_compositing_images(renderer, parent, artists, suppress_composite=None)
[#24] setupext.py
  L573 FreeType.add_flags(cls, ext)
  L256 pkg_config_setup_extension(ext, package, atleast_version=None, alt_exec=None, default_libraries=())
[#25] examples/misc/demo_agg_filter.py
  L210 drop_shadow_line(ax)
[#26] lib/matplotlib/axes/_axes.py
  L198 Axes.legend(self, *args, **kwargs)
  L779 Axes.axvline(self, x=0, ymin=0, ymax=1, **kwargs)
[#27] lib/matplotlib/widgets.py
  L2153 MultiCursor._update(self)
  L2893 SpanSelector._draw_shape(self, vmin, vmax)
  L787 RangeSlider._update_selection_poly(self, vmin, vmax)
  L2285 _SelectorWidget.update(self)
[#28] examples/misc/logos2.py
  L36 create_icon_axes(fig, ax_position, lw_bars, lw_grid, lw_border, rgrid)
[#29] lib/matplotlib/tri/_triinterpolate.py
  L830 _ReducedHCT_Element.get_bending_matrices(self, J, ecc)
[#30] lib/mpl_toolkits/mplot3d/art3d.py
  L636 Path3DCollection.draw(self, renderer)
  L262 Line3D.draw(self, renderer)
  L358 Line3DCollection.do_3d_projection(self)
  L149 Text3D.draw(self, renderer)
[#31] examples/event_handling/pong_sgskip.py
  L193 Game.draw(self)
[#32] lib/matplotlib/backends/backend_wx.py
  L594 _FigureCanvasWxBase.gui_repaint(self, drawDC=None)
  L870 FigureCanvasWx._print_image(self, filetype, filename)
[#33] examples/event_handling/pick_event_demo2.py
  L34 onpick(event)
[#34] lib/matplotlib/backends/backend_tkcairo.py
  L11 FigureCanvasTkCairo.draw(self)
[#35] lib/matplotlib/_enums.py
  L159 CapStyle.demo()
[#36] lib/mpl_toolkits/mplot3d/axis3d.py
  L324 Axis.draw_pane(self, renderer)
[#37] lib/matplotlib/colors.py  ◀ GOLD
  L1382 TwoSlopeNorm.__init__(self, vcenter, vmin=None, vmax=None)  ◀ GOLD
  L1465 TwoSlopeNorm.inverse(self, value)  ◀ GOLD
[#38] lib/matplotlib/backends/backend_webagg.py
  L177 WebAggApplication.__init__(self, url_prefix='')
[#39] lib/matplotlib/offsetbox.py
  L900 AuxTransformBox.draw(self, renderer)
  L1210 OffsetImage.draw(self, renderer)
[#40] lib/matplotlib/dviread.py
  L456 Dvi._bop(self, c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, p)
[#41] lib/matplotlib/backends/backend_gtk3cairo.py
  L9 FigureCanvasGTK3Cairo.on_draw_event(self, widget, ctx)
[#42] examples/event_handling/data_browser.py
  L72 PointBrowser.update(self)
```

## Pure 10k model response

```text
REASONING: The issue arises from the way the `LogNorm` normalization is applied to the mappable object after the colorbar has been created. In earlier versions of Matplotlib, the `LogNorm` normalization was correctly applied to the mappable object, but in Matplotlib 3.6.3, this behavior has changed. The `LogNorm` normalization requires that the `vmin` and `vmax` values are valid for the range of the data being plotted. However, when the `norm` attribute of the mappable object is changed after the colorbar has been created, the `vmin` and `vmax` values are not updated correctly, leading to the `ValueError`.

FILES:
matplotlib/cm.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends/backend_wx.py
matplotlib/backends/backend_tkcairo.py
matplotlib/backends/backend_webagg.py
matplotlib/offsetbox.py
matplotlib/dviread.py
matplotlib/backends/backend_gtk3cairo.py
matplotlib/artist.py
matplotlib/figure.py
matplotlib/colorbar.py
matplotlib/axes/_base.py
matplotlib/ticker.py
matplotlib/backends/backend_agg.py
matplotlib/backends/backend_pdf.py
matplotlib/backends/backend_ps.py
matplotlib/backends/backend_gtk3.py
matplotlib/backends
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
[Bug]: Setting norm with existing colorbar fails with 3.6.3
### Bug summary

Setting the norm to a `LogNorm` after the colorbar has been created (e.g. in interactive code) fails with an `Invalid vmin` value in matplotlib 3.6.3.

The same code worked in previous matplotlib versions.

Not that vmin and vmax are explicitly set to values valid for `LogNorm` and no negative values (or values == 0) exist in the input data.

### Code for reproduction

```python
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import numpy as np

# create some random data to fill a 2d plot
rng = np.random.default_rng(0)
img = rng.uniform(1, 5, (25, 25))

# plot it
fig, ax = plt.subplots(layout="constrained")
plot = ax.pcolormesh(img)
cbar = fig.colorbar(plot, ax=ax)

vmin = 1
vmax = 5

plt.ion()
fig.show()
plt.pause(0.5)

plot.norm = LogNorm(vmin, vmax)
plot.autoscale()
plt.pause(0.5)
```


### Actual outcome

```
Traceback (most recent call last):
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/backends/backend_qt.py", line 454, in _draw_idle
    self.draw()
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/backends/backend_agg.py", line 405, in draw
    self.figure.draw(self.renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/artist.py", line 74, in draw_wrapper
    result = draw(artist, renderer, *args, **kwargs)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/figure.py", line 3082, in draw
    mimage._draw_list_compositing_images(
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/image.py", line 131, in _draw_list_compositing_images
    a.draw(renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/axes/_base.py", line 3100, in draw
    mimage._draw_list_compositing_images(
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/image.py", line 131, in _draw_list_compositing_images
    a.draw(renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/artist.py", line 51, in draw_wrapper
    return draw(artist, renderer)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/collections.py", line 2148, in draw
    self.update_scalarmappable()
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/collections.py", line 891, in update_scalarmappable
    self._mapped_colors = self.to_rgba(self._A, self._alpha)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/cm.py", line 511, in to_rgba
    x = self.norm(x)
  File "/home/mnoethe/.local/conda/envs/cta-dev/lib/python3.9/site-packages/matplotlib/colors.py", line 1694, in __call__
    raise ValueError("Invalid vmin or vmax")
ValueError: Invalid vmin or vmax
```

### Expected outcome

Works, colorbar and mappable are updated with new norm.

### Additional information

_No response_

### Operating system

Linux

### Matplotlib Version

3.6.3 (works with 3.6.2)

### Matplotlib Backend

Multpiple backends tested, same error in all (Qt5Agg, TkAgg, agg, ...)

### Python version

3.9.15

### Jupyter version

not in jupyter

### Installation

conda

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
lib/matplotlib/artist.py
  L1757 setp(obj, *args, file=None, **kwargs)
  L24 _prevent_rasterization(draw)
  L88 _finalize_rasterization(draw)
  L45 allow_rasterization(draw)
  L988 Artist.draw(self, renderer)
  L1319 Artist.format_cursor_data(self, data)
lib/matplotlib/backends/_backend_tk.py
  L790 NavigationToolbar2Tk._Button(self, text, image_file, toggle, command)
lib/matplotlib/figure.py
  L2300 SubFigure.draw(self, renderer)
  L3101 Figure.draw(self, renderer)
  L2880 Figure.figimage(self, X, xo=0, yo=0, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, origin=None, resize=False, **kwargs)
  L992 FigureBase.legend(self, *args, **kwargs)
  L3140 Figure.draw_artist(self, a)
lib/matplotlib/cm.py
  L405 ScalarMappable._scale_norm(self, norm, vmin, vmax)
  L427 ScalarMappable.to_rgba(self, x, alpha=None, bytes=False, norm=True)
  L533 ScalarMappable.get_clim(self)
  L539 ScalarMappable.set_clim(self, vmin=None, vmax=None)
lib/matplotlib/__init__.py
  L159 _parse_to_version_info(version_str)
  L1281 _init_tests()
  L572 matplotlib_fname()
  L831 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
  L1120 rc_context(rc=None, fname=None)
  L537 get_configdir()
lib/matplotlib/backends/backend_qt.py
  L429 FigureCanvasQT.draw(self)
  L460 FigureCanvasQT._draw_idle(self)
  L473 FigureCanvasQT.drawRectangle(self, rect)
lib/matplotlib/backends/backend_macosx.py
  L53 FigureCanvasMac.draw_idle(self)
  L43 FigureCanvasMac.draw(self)
  L136 NavigationToolbar2Mac.prepare_configure_subplots(self)
lib/matplotlib/backends/backend_pgf.py
  L779 FigureCanvasPgf._print_pgf_to_fh(self, fh, *, bbox_inches_restore=None)
lib/matplotlib/colorbar.py
  L1118 Colorbar._mesh(self)
  L1320 Colorbar._get_view(self)
  L493 Colorbar.update_normal(self, mappable)
  L1325 Colorbar._set_view(self, view)
  L522 Colorbar.draw_all(self)
  L140 _ColorbarSpine.draw(self, renderer)
lib/matplotlib/axis.py
  L294 Tick.draw(self, renderer)
lib/matplotlib/axes/_base.py
  L4560 _draw_rasterized(figure, artists, renderer)
  L3072 _AxesBase.draw_artist(self, a)
lib/matplotlib/ticker.py
  L2767 LogitLocator.tick_values(self, vmin, vmax)
  L2685 AsinhLocator.tick_values(self, vmin, vmax)
lib/matplotlib/backends/backend_agg.py
  L444 FigureCanvasAgg.print_raw(self, filename_or_obj)
  L289 RendererAgg.option_image_nocomposite(self)
  L392 FigureCanvasAgg.draw(self)
lib/matplotlib/backends/backend_pdf.py
  L2156 RendererPdf.draw_gouraud_triangle(self, gc, points, colors, trans)
  L2160 RendererPdf.draw_gouraud_triangles(self, gc, points, colors, trans)
  L2483 GraphicsContextPdf.stroke(self)
  L2009 RendererPdf.draw_image(self, gc, x, y, im, transform=None)
  L2452 RendererPdf._draw_xobject_glyph(self, font, fontsize, glyph_idx, x, y)
lib/matplotlib/backends/backend_ps.py
  L708 RendererPS.draw_gouraud_triangle(self, gc, points, colors, trans)
lib/matplotlib/backends/backend_gtk3.py
  L282 FigureCanvasGTK3.draw_idle(self)
  L273 FigureCanvasGTK3.on_draw_event(self, widget, ctx)
  L277 FigureCanvasGTK3.draw(self)
  L238 FigureCanvasGTK3._draw_rubberband(self, rect)
lib/mpl_toolkits/mplot3d/axes3d.py
  L1802 Axes3D.plot_trisurf(self, *args, color=None, norm=None, vmin=None, vmax=None, lightsource=None, **kwargs)
  L440 Axes3D.draw(self, renderer)
lib/matplotlib/backend_bases.py
  L736 RendererBase._draw_disabled(self)
  L291 RendererBase.draw_gouraud_triangle(self, gc, points, colors, transform)
  L308 RendererBase.draw_gouraud_triangles(self, gc, triangles_array, colors_array, transform)
  L1572 _get_renderer(figure, print_method=None)
  L1700 FigureCanvasBase._fix_ipython_backend2gui(cls)
lib/matplotlib/pyplot.py
  L845 _auto_draw_if_interactive(fig, val)
lib/matplotlib/backend_tools.py
  L570 ToolViewsPositions.update_home_views(self, figure=None)
  L507 ToolViewsPositions.update_view(self)
  L582 ToolViewsPositions.home(self)
  L487 ToolViewsPositions.add_figure(self, figure)
lib/matplotlib/patches.py
  L583 Patch.draw(self, renderer)
  L533 Patch._draw_paths_with_artist_properties(self, renderer, draw_path_args_list)
  L4354 FancyArrowPatch.draw(self, renderer)
lib/matplotlib/lines.py
  L1512 _AxLine.draw(self, renderer)
lib/matplotlib/image.py
  L113 _draw_list_compositing_images(renderer, parent, artists, suppress_composite=None)
setupext.py
  L573 FreeType.add_flags(cls, ext)
  L256 pkg_config_setup_extension(ext, package, atleast_version=None, alt_exec=None, default_libraries=())
examples/misc/demo_agg_filter.py
  L210 drop_shadow_line(ax)
lib/matplotlib/axes/_axes.py
  L198 Axes.legend(self, *args, **kwargs)
  L779 Axes.axvline(self, x=0, ymin=0, ymax=1, **kwargs)
lib/matplotlib/widgets.py
  L2153 MultiCursor._update(self)
  L2893 SpanSelector._draw_shape(self, vmin, vmax)
  L787 RangeSlider._update_selection_poly(self, vmin, vmax)
  L2285 _SelectorWidget.update(self)
examples/misc/logos2.py
  L36 create_icon_axes(fig, ax_position, lw_bars, lw_grid, lw_border, rgrid)
lib/matplotlib/tri/_triinterpolate.py
  L830 _ReducedHCT_Element.get_bending_matrices(self, J, ecc)
lib/mpl_toolkits/mplot3d/art3d.py
  L636 Path3DCollection.draw(self, renderer)
  L262 Line3D.draw(self, renderer)
  L358 Line3DCollection.do_3d_projection(self)
  L149 Text3D.draw(self, renderer)
examples/event_handling/pong_sgskip.py
  L193 Game.draw(self)
lib/matplotlib/backends/backend_wx.py
  L594 _FigureCanvasWxBase.gui_repaint(self, drawDC=None)
  L870 FigureCanvasWx._print_image(self, filetype, filename)
examples/event_handling/pick_event_demo2.py
  L34 onpick(event)
lib/matplotlib/backends/backend_tkcairo.py
  L11 FigureCanvasTkCairo.draw(self)
lib/matplotlib/_enums.py
  L159 CapStyle.demo()
lib/mpl_toolkits/mplot3d/axis3d.py
  L324 Axis.draw_pane(self, renderer)
lib/matplotlib/colors.py
  L1382 TwoSlopeNorm.__init__(self, vcenter, vmin=None, vmax=None)
  L1465 TwoSlopeNorm.inverse(self, value)
lib/matplotlib/backends/backend_webagg.py
  L177 WebAggApplication.__init__(self, url_prefix='')
lib/matplotlib/offsetbox.py
  L900 AuxTransformBox.draw(self, renderer)
  L1210 OffsetImage.draw(self, renderer)
lib/matplotlib/dviread.py
  L456 Dvi._bop(self, c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, p)
lib/matplotlib/backends/backend_gtk3cairo.py
  L9 FigureCanvasGTK3Cairo.on_draw_event(self, widget, ctx)
examples/event_handling/data_browser.py
  L72 PointBrowser.update(self)
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
