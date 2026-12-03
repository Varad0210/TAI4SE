# matplotlib__matplotlib-25079 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `lib/matplotlib/colors.py` |
| Gold in BM25 view | ✅ #37 of 44 files |
| View tokens | 2955 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `lib/matplotlib/colorbar.py`, `lib/matplotlib/artist.py`, `lib/matplotlib/axes/_base.py` (+7) |
| SWE-agent `none` | ❌ | submitted | 9 | `lib/matplotlib/colorbar.py` |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ❌ | submitted | 11 | `lib/matplotlib/colorbar.py` |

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

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] lib/matplotlib/artist.py
  L1757 setp(obj, *args, file=None, **kwargs)
  L24 _prevent_rasterization(draw)
    calls: draw
  L88 _finalize_rasterization(draw)
    calls: draw
  L45 allow_rasterization(draw)
    calls: draw
  L988 Artist.draw(self, renderer)
    calls: Artist.get_visible
  L1319 Artist.format_cursor_data(self, data)
    calls: TwoSlopeNorm.inverse
  [bridge] L847 Artist.get_visible(self)
    called by: SubFigure.draw, Figure.draw, Tick.draw
  [bridge] L618 Artist.get_gid(self)
    called by: SubFigure.draw, Figure.draw, Tick.draw
[#2] lib/matplotlib/backends/_backend_tk.py
  L790 NavigationToolbar2Tk._Button(self, text, image_file, toggle, command)
[#3] lib/matplotlib/figure.py
  L2300 SubFigure.draw(self, renderer)
    calls: _draw_list_compositing_images, Artist.get_visible, _SelectorWidget.get_visible
  L3101 Figure.draw(self, renderer)
    calls: _draw_list_compositing_images, Artist.get_visible, _SelectorWidget.get_visible
  L2880 Figure.figimage(self, X, xo=0, yo=0, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, origin=None, resize=False, **kwargs)
    calls: ScalarMappable.set_clim
  L992 FigureBase.legend(self, *args, **kwargs)
    called by: Game.draw
  L3140 Figure.draw_artist(self, a)
    called by: MultiCursor._update, Game.draw, _SelectorWidget.update
[#4] lib/matplotlib/cm.py
  L405 ScalarMappable._scale_norm(self, norm, vmin, vmax)
    calls: ScalarMappable.set_clim
  L427 ScalarMappable.to_rgba(self, x, alpha=None, bytes=False, norm=True)
    called by: Axes3D.plot_trisurf
  L533 ScalarMappable.get_clim(self)
  L539 ScalarMappable.set_clim(self, vmin=None, vmax=None)
    called by: ScalarMappable._scale_norm, Axes3D.plot_trisurf, Figure.figimage
[#5] lib/matplotlib/__init__.py
  L159 _parse_to_version_info(version_str)
  L1281 _init_tests()
  L572 matplotlib_fname()
    calls: get_configdir
  L831 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
  L1120 rc_context(rc=None, fname=None)
    called by: create_icon_axes
  L537 get_configdir()
    called by: matplotlib_fname
[#6] lib/matplotlib/backends/backend_qt.py
  L429 FigureCanvasQT.draw(self)
    calls: _setattr_cm
    called by: FigureCanvasQT._draw_idle
  L460 FigureCanvasQT._draw_idle(self)
    calls: FigureCanvasQT.draw
  L473 FigureCanvasQT.drawRectangle(self, rect)
[#7] lib/matplotlib/backends/backend_macosx.py
  L53 FigureCanvasMac.draw_idle(self)
    called by: _auto_draw_if_interactive, MultiCursor._update, Game.draw
  L43 FigureCanvasMac.draw(self)
    calls: _setattr_cm
    overrides: FigureCanvasAgg.draw
  L136 NavigationToolbar2Mac.prepare_configure_subplots(self)
[#8] lib/matplotlib/backends/backend_pgf.py
  L779 FigureCanvasPgf._print_pgf_to_fh(self, fh, *, bbox_inches_restore=None)
[#9] lib/matplotlib/colorbar.py
  L1118 Colorbar._mesh(self)
    calls: TwoSlopeNorm.inverse, _setattr_cm
  L1320 Colorbar._get_view(self)
    called by: ToolViewsPositions.update_home_views
  L493 Colorbar.update_normal(self, mappable)
  L1325 Colorbar._set_view(self, view)
    called by: ToolViewsPositions.update_view
  L522 Colorbar.draw_all(self)
  L140 _ColorbarSpine.draw(self, renderer)
[#10] lib/matplotlib/axis.py
  L294 Tick.draw(self, renderer)
    calls: Artist.get_visible, _SelectorWidget.get_visible
    overrides: Artist.draw
[#11] lib/matplotlib/axes/_base.py
  L4560 _draw_rasterized(figure, artists, renderer)
  L3072 _AxesBase.draw_artist(self, a)
    called by: MultiCursor._update, Game.draw, _SelectorWidget.update
[#12] lib/matplotlib/ticker.py
  L2767 LogitLocator.tick_values(self, vmin, vmax)
  L2685 AsinhLocator.tick_values(self, vmin, vmax)
[#13] lib/matplotlib/backends/backend_agg.py
  L444 FigureCanvasAgg.print_raw(self, filename_or_obj)
  L289 RendererAgg.option_image_nocomposite(self)
    called by: _draw_list_compositing_images
  L392 FigureCanvasAgg.draw(self)
[#14] lib/matplotlib/backends/backend_pdf.py
  L2156 RendererPdf.draw_gouraud_triangle(self, gc, points, colors, trans)
    calls: RendererPdf.draw_gouraud_triangles
  L2160 RendererPdf.draw_gouraud_triangles(self, gc, points, colors, trans)
    called by: RendererPdf.draw_gouraud_triangle
  L2483 GraphicsContextPdf.stroke(self)
  L2009 RendererPdf.draw_image(self, gc, x, y, im, transform=None)
    called by: _draw_list_compositing_images
  L2452 RendererPdf._draw_xobject_glyph(self, font, fontsize, glyph_idx, x, y)
[#15] lib/matplotlib/backends/backend_ps.py
  L708 RendererPS.draw_gouraud_triangle(self, gc, points, colors, trans)
[#16] lib/matplotlib/backends/backend_gtk3.py
  L282 FigureCanvasGTK3.draw_idle(self)
    calls: FigureCanvasGTK3.draw
    called by: _auto_draw_if_interactive, MultiCursor._update
  L273 FigureCanvasGTK3.on_draw_event(self, widget, ctx)
  L277 FigureCanvasGTK3.draw(self)
    called by: FigureCanvasGTK3.draw_idle
  L238 FigureCanvasGTK3._draw_rubberband(self, rect)
[#17] lib/mpl_toolkits/mplot3d/axes3d.py
  L1802 Axes3D.plot_trisurf(self, *args, color=None, norm=None, vmin=None, vmax=None, lightsource=None, **kwargs)
    calls: ScalarMappable.to_rgba, ScalarMappable.set_clim
  L440 Axes3D.draw(self, renderer)
    calls: Line3DCollection.do_3d_projection, Axis.draw_pane, Artist.get_visible
[#18] lib/matplotlib/backend_bases.py
  L736 RendererBase._draw_disabled(self)
    calls: _setattr_cm
  L291 RendererBase.draw_gouraud_triangle(self, gc, points, colors, transform)
  L308 RendererBase.draw_gouraud_triangles(self, gc, triangles_array, colors_array, transform)
  L1572 _get_renderer(figure, print_method=None)
    calls: _setattr_cm
    called by: _SelectorWidget.update
  L1700 FigureCanvasBase._fix_ipython_backend2gui(cls)
  [bridge] L2064 FigureCanvasBase.draw_idle(self, *args, **kwargs)
    called by: _auto_draw_if_interactive, MultiCursor._update, Game.draw
  [bridge] L180 RendererBase.open_group(self, s, gid=None)
    called by: SubFigure.draw, Figure.draw, Tick.draw
  [bridge] L187 RendererBase.close_group(self, s)
    called by: SubFigure.draw, Figure.draw, Tick.draw
  [bridge] L873 GraphicsContextBase.get_gid(self)
    called by: SubFigure.draw, Figure.draw, Tick.draw
[#19] lib/matplotlib/pyplot.py
  L845 _auto_draw_if_interactive(fig, val)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, FigureCanvasBase.draw_idle
  [bridge] L973 draw()
    calls: FigureCanvasMac.draw_idle
    called by: _prevent_rasterization, _finalize_rasterization
[#20] lib/matplotlib/backend_tools.py
  L570 ToolViewsPositions.update_home_views(self, figure=None)
    calls: Colorbar._get_view
    called by: ToolViewsPositions.add_figure
  L507 ToolViewsPositions.update_view(self)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, Colorbar._set_view
  L582 ToolViewsPositions.home(self)
  L487 ToolViewsPositions.add_figure(self, figure)
    calls: ToolViewsPositions.update_home_views
[#21] lib/matplotlib/patches.py
  L583 Patch.draw(self, renderer)
    calls: Patch._draw_paths_with_artist_properties, Artist.get_visible
    overrides: Artist.draw
  L533 Patch._draw_paths_with_artist_properties(self, renderer, draw_path_args_list)
    calls: Artist.get_gid
    called by: Patch.draw, FancyArrowPatch.draw
  L4354 FancyArrowPatch.draw(self, renderer)
    calls: Patch._draw_paths_with_artist_properties, Artist.get_visible
    overrides: Patch.draw
[#22] lib/matplotlib/lines.py
  L1512 _AxLine.draw(self, renderer)
[#23] lib/matplotlib/image.py
  L113 _draw_list_compositing_images(renderer, parent, artists, suppress_composite=None)
    calls: RendererPdf.draw_image
    called by: SubFigure.draw, Figure.draw
[#24] setupext.py
  L573 FreeType.add_flags(cls, ext)
    calls: pkg_config_setup_extension
  L256 pkg_config_setup_extension(ext, package, atleast_version=None, alt_exec=None, default_libraries=())
    called by: FreeType.add_flags
[#25] examples/misc/demo_agg_filter.py
  L210 drop_shadow_line(ax)
[#26] lib/matplotlib/axes/_axes.py
  L198 Axes.legend(self, *args, **kwargs)
    called by: Game.draw
  L779 Axes.axvline(self, x=0, ymin=0, ymax=1, **kwargs)
[#27] lib/matplotlib/widgets.py
  L2153 MultiCursor._update(self)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, Figure.draw_artist
  L2893 SpanSelector._draw_shape(self, vmin, vmax)
  L787 RangeSlider._update_selection_poly(self, vmin, vmax)
  L2285 _SelectorWidget.update(self)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, _get_renderer
  [bridge] L2426 _SelectorWidget.get_visible(self)
    called by: SubFigure.draw, Figure.draw, Tick.draw
[#28] examples/misc/logos2.py
  L36 create_icon_axes(fig, ax_position, lw_bars, lw_grid, lw_border, rgrid)
    calls: rc_context
[#29] lib/matplotlib/tri/_triinterpolate.py
  L830 _ReducedHCT_Element.get_bending_matrices(self, J, ecc)
[#30] lib/mpl_toolkits/mplot3d/art3d.py
  L636 Path3DCollection.draw(self, renderer)
    calls: _setattr_cm
  L262 Line3D.draw(self, renderer)
  L358 Line3DCollection.do_3d_projection(self)
    called by: Axes3D.draw
  L149 Text3D.draw(self, renderer)
    calls: _setattr_cm
[#31] examples/event_handling/pong_sgskip.py
  L193 Game.draw(self)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, Axes.legend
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
    calls: Artist.get_gid, RendererBase.open_group
    called by: Axes3D.draw
[#37] lib/matplotlib/colors.py  ◀ GOLD
  L1382 TwoSlopeNorm.__init__(self, vcenter, vmin=None, vmax=None)  ◀ GOLD
  L1465 TwoSlopeNorm.inverse(self, value)  ◀ GOLD
    called by: Colorbar._mesh, Artist.format_cursor_data  ◀ GOLD
[#38] lib/matplotlib/backends/backend_webagg.py
  L177 WebAggApplication.__init__(self, url_prefix='')
[#39] lib/matplotlib/offsetbox.py
  L900 AuxTransformBox.draw(self, renderer)
  L1210 OffsetImage.draw(self, renderer)
[#40] lib/matplotlib/dviread.py
  L456 Dvi._bop(self, c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, p)
[#41] lib/matplotlib/backends/backend_gtk3cairo.py
  L9 FigureCanvasGTK3Cairo.on_draw_event(self, widget, ctx)
    overrides: FigureCanvasGTK3.on_draw_event
[#42] examples/event_handling/data_browser.py
  L72 PointBrowser.update(self)
[#43] lib/matplotlib/cbook.py
  [bridge] L1940 _setattr_cm(obj, **kwargs)
    called by: FigureCanvasQT.draw, Colorbar._mesh, RendererBase._draw_disabled
[#44] lib/matplotlib/backends/backend_svg.py
  [bridge] L663 RendererSVG.open_group(self, s, gid=None)
    called by: SubFigure.draw, Figure.draw, Tick.draw
```

## Pure 10k model response

```text
REASONING: The issue arises from the way the `LogNorm` normalization is being applied to the `ScalarMappable` object after the colorbar has been created. The `ScalarMappable` object's `norm` attribute is being updated, but the colorbar does not automatically update to reflect this change. This results in an invalid `vmin` value when the colorbar is drawn.

FILES:
lib/matplotlib/colorbar.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/matplotlib/backends/backend_pgf.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/backends/backend_webagg.py
lib/matplotlib/backends/backend_svg.py
lib/matplotlib/cbook.py
lib/matplotlib/offsetbox.py
lib/matplotlib/dviread.py
lib/matplotlib/backends/backend_gtk3cairo.py
lib/matplotlib/artist.py
lib/matplotlib/axes/_base.py
lib/matplotlib/backends/_backend_tk.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_macosx.py
lib/mat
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
    calls: draw
  L88 _finalize_rasterization(draw)
    calls: draw
  L45 allow_rasterization(draw)
    calls: draw
  L988 Artist.draw(self, renderer)
    calls: Artist.get_visible
  L1319 Artist.format_cursor_data(self, data)
    calls: TwoSlopeNorm.inverse
  [bridge] L847 Artist.get_visible(self)
    called by: SubFigure.draw, Figure.draw, Tick.draw
  [bridge] L618 Artist.get_gid(self)
    called by: SubFigure.draw, Figure.draw, Tick.draw
lib/matplotlib/backends/_backend_tk.py
  L790 NavigationToolbar2Tk._Button(self, text, image_file, toggle, command)
lib/matplotlib/figure.py
  L2300 SubFigure.draw(self, renderer)
    calls: _draw_list_compositing_images, Artist.get_visible, _SelectorWidget.get_visible
  L3101 Figure.draw(self, renderer)
    calls: _draw_list_compositing_images, Artist.get_visible, _SelectorWidget.get_visible
  L2880 Figure.figimage(self, X, xo=0, yo=0, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, origin=None, resize=False, **kwargs)
    calls: ScalarMappable.set_clim
  L992 FigureBase.legend(self, *args, **kwargs)
    called by: Game.draw
  L3140 Figure.draw_artist(self, a)
    called by: MultiCursor._update, Game.draw, _SelectorWidget.update
lib/matplotlib/cm.py
  L405 ScalarMappable._scale_norm(self, norm, vmin, vmax)
    calls: ScalarMappable.set_clim
  L427 ScalarMappable.to_rgba(self, x, alpha=None, bytes=False, norm=True)
    called by: Axes3D.plot_trisurf
  L533 ScalarMappable.get_clim(self)
  L539 ScalarMappable.set_clim(self, vmin=None, vmax=None)
    called by: ScalarMappable._scale_norm, Axes3D.plot_trisurf, Figure.figimage
lib/matplotlib/__init__.py
  L159 _parse_to_version_info(version_str)
  L1281 _init_tests()
  L572 matplotlib_fname()
    calls: get_configdir
  L831 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
  L1120 rc_context(rc=None, fname=None)
    called by: create_icon_axes
  L537 get_configdir()
    called by: matplotlib_fname
lib/matplotlib/backends/backend_qt.py
  L429 FigureCanvasQT.draw(self)
    calls: _setattr_cm
    called by: FigureCanvasQT._draw_idle
  L460 FigureCanvasQT._draw_idle(self)
    calls: FigureCanvasQT.draw
  L473 FigureCanvasQT.drawRectangle(self, rect)
lib/matplotlib/backends/backend_macosx.py
  L53 FigureCanvasMac.draw_idle(self)
    called by: _auto_draw_if_interactive, MultiCursor._update, Game.draw
  L43 FigureCanvasMac.draw(self)
    calls: _setattr_cm
    overrides: FigureCanvasAgg.draw
  L136 NavigationToolbar2Mac.prepare_configure_subplots(self)
lib/matplotlib/backends/backend_pgf.py
  L779 FigureCanvasPgf._print_pgf_to_fh(self, fh, *, bbox_inches_restore=None)
lib/matplotlib/colorbar.py
  L1118 Colorbar._mesh(self)
    calls: TwoSlopeNorm.inverse, _setattr_cm
  L1320 Colorbar._get_view(self)
    called by: ToolViewsPositions.update_home_views
  L493 Colorbar.update_normal(self, mappable)
  L1325 Colorbar._set_view(self, view)
    called by: ToolViewsPositions.update_view
  L522 Colorbar.draw_all(self)
  L140 _ColorbarSpine.draw(self, renderer)
lib/matplotlib/axis.py
  L294 Tick.draw(self, renderer)
    calls: Artist.get_visible, _SelectorWidget.get_visible
    overrides: Artist.draw
lib/matplotlib/axes/_base.py
  L4560 _draw_rasterized(figure, artists, renderer)
  L3072 _AxesBase.draw_artist(self, a)
    called by: MultiCursor._update, Game.draw, _SelectorWidget.update
lib/matplotlib/ticker.py
  L2767 LogitLocator.tick_values(self, vmin, vmax)
  L2685 AsinhLocator.tick_values(self, vmin, vmax)
lib/matplotlib/backends/backend_agg.py
  L444 FigureCanvasAgg.print_raw(self, filename_or_obj)
  L289 RendererAgg.option_image_nocomposite(self)
    called by: _draw_list_compositing_images
  L392 FigureCanvasAgg.draw(self)
lib/matplotlib/backends/backend_pdf.py
  L2156 RendererPdf.draw_gouraud_triangle(self, gc, points, colors, trans)
    calls: RendererPdf.draw_gouraud_triangles
  L2160 RendererPdf.draw_gouraud_triangles(self, gc, points, colors, trans)
    called by: RendererPdf.draw_gouraud_triangle
  L2483 GraphicsContextPdf.stroke(self)
  L2009 RendererPdf.draw_image(self, gc, x, y, im, transform=None)
    called by: _draw_list_compositing_images
  L2452 RendererPdf._draw_xobject_glyph(self, font, fontsize, glyph_idx, x, y)
lib/matplotlib/backends/backend_ps.py
  L708 RendererPS.draw_gouraud_triangle(self, gc, points, colors, trans)
lib/matplotlib/backends/backend_gtk3.py
  L282 FigureCanvasGTK3.draw_idle(self)
    calls: FigureCanvasGTK3.draw
    called by: _auto_draw_if_interactive, MultiCursor._update
  L273 FigureCanvasGTK3.on_draw_event(self, widget, ctx)
  L277 FigureCanvasGTK3.draw(self)
    called by: FigureCanvasGTK3.draw_idle
  L238 FigureCanvasGTK3._draw_rubberband(self, rect)
lib/mpl_toolkits/mplot3d/axes3d.py
  L1802 Axes3D.plot_trisurf(self, *args, color=None, norm=None, vmin=None, vmax=None, lightsource=None, **kwargs)
    calls: ScalarMappable.to_rgba, ScalarMappable.set_clim
  L440 Axes3D.draw(self, renderer)
    calls: Line3DCollection.do_3d_projection, Axis.draw_pane, Artist.get_visible
lib/matplotlib/backend_bases.py
  L736 RendererBase._draw_disabled(self)
    calls: _setattr_cm
  L291 RendererBase.draw_gouraud_triangle(self, gc, points, colors, transform)
  L308 RendererBase.draw_gouraud_triangles(self, gc, triangles_array, colors_array, transform)
  L1572 _get_renderer(figure, print_method=None)
    calls: _setattr_cm
    called by: _SelectorWidget.update
  L1700 FigureCanvasBase._fix_ipython_backend2gui(cls)
  [bridge] L2064 FigureCanvasBase.draw_idle(self, *args, **kwargs)
    called by: _auto_draw_if_interactive, MultiCursor._update, Game.draw
  [bridge] L180 RendererBase.open_group(self, s, gid=None)
    called by: SubFigure.draw, Figure.draw, Tick.draw
  [bridge] L187 RendererBase.close_group(self, s)
    called by: SubFigure.draw, Figure.draw, Tick.draw
  [bridge] L873 GraphicsContextBase.get_gid(self)
    called by: SubFigure.draw, Figure.draw, Tick.draw
lib/matplotlib/pyplot.py
  L845 _auto_draw_if_interactive(fig, val)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, FigureCanvasBase.draw_idle
  [bridge] L973 draw()
    calls: FigureCanvasMac.draw_idle
    called by: _prevent_rasterization, _finalize_rasterization
lib/matplotlib/backend_tools.py
  L570 ToolViewsPositions.update_home_views(self, figure=None)
    calls: Colorbar._get_view
    called by: ToolViewsPositions.add_figure
  L507 ToolViewsPositions.update_view(self)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, Colorbar._set_view
  L582 ToolViewsPositions.home(self)
  L487 ToolViewsPositions.add_figure(self, figure)
    calls: ToolViewsPositions.update_home_views
lib/matplotlib/patches.py
  L583 Patch.draw(self, renderer)
    calls: Patch._draw_paths_with_artist_properties, Artist.get_visible
    overrides: Artist.draw
  L533 Patch._draw_paths_with_artist_properties(self, renderer, draw_path_args_list)
    calls: Artist.get_gid
    called by: Patch.draw, FancyArrowPatch.draw
  L4354 FancyArrowPatch.draw(self, renderer)
    calls: Patch._draw_paths_with_artist_properties, Artist.get_visible
    overrides: Patch.draw
lib/matplotlib/lines.py
  L1512 _AxLine.draw(self, renderer)
lib/matplotlib/image.py
  L113 _draw_list_compositing_images(renderer, parent, artists, suppress_composite=None)
    calls: RendererPdf.draw_image
    called by: SubFigure.draw, Figure.draw
setupext.py
  L573 FreeType.add_flags(cls, ext)
    calls: pkg_config_setup_extension
  L256 pkg_config_setup_extension(ext, package, atleast_version=None, alt_exec=None, default_libraries=())
    called by: FreeType.add_flags
examples/misc/demo_agg_filter.py
  L210 drop_shadow_line(ax)
lib/matplotlib/axes/_axes.py
  L198 Axes.legend(self, *args, **kwargs)
    called by: Game.draw
  L779 Axes.axvline(self, x=0, ymin=0, ymax=1, **kwargs)
lib/matplotlib/widgets.py
  L2153 MultiCursor._update(self)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, Figure.draw_artist
  L2893 SpanSelector._draw_shape(self, vmin, vmax)
  L787 RangeSlider._update_selection_poly(self, vmin, vmax)
  L2285 _SelectorWidget.update(self)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, _get_renderer
  [bridge] L2426 _SelectorWidget.get_visible(self)
    called by: SubFigure.draw, Figure.draw, Tick.draw
examples/misc/logos2.py
  L36 create_icon_axes(fig, ax_position, lw_bars, lw_grid, lw_border, rgrid)
    calls: rc_context
lib/matplotlib/tri/_triinterpolate.py
  L830 _ReducedHCT_Element.get_bending_matrices(self, J, ecc)
lib/mpl_toolkits/mplot3d/art3d.py
  L636 Path3DCollection.draw(self, renderer)
    calls: _setattr_cm
  L262 Line3D.draw(self, renderer)
  L358 Line3DCollection.do_3d_projection(self)
    called by: Axes3D.draw
  L149 Text3D.draw(self, renderer)
    calls: _setattr_cm
examples/event_handling/pong_sgskip.py
  L193 Game.draw(self)
    calls: FigureCanvasMac.draw_idle, FigureCanvasGTK3.draw_idle, Axes.legend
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
    calls: Artist.get_gid, RendererBase.open_group
    called by: Axes3D.draw
lib/matplotlib/colors.py
  L1382 TwoSlopeNorm.__init__(self, vcenter, vmin=None, vmax=None)
  L1465 TwoSlopeNorm.inverse(self, value)
    called by: Colorbar._mesh, Artist.format_cursor_data
lib/matplotlib/backends/backend_webagg.py
  L177 WebAggApplication.__init__(self, url_prefix='')
lib/matplotlib/offsetbox.py
  L900 AuxTransformBox.draw(self, renderer)
  L1210 OffsetImage.draw(self, renderer)
lib/matplotlib/dviread.py
  L456 Dvi._bop(self, c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, p)
lib/matplotlib/backends/backend_gtk3cairo.py
  L9 FigureCanvasGTK3Cairo.on_draw_event(self, widget, ctx)
    overrides: FigureCanvasGTK3.on_draw_event
examples/event_handling/data_browser.py
  L72 PointBrowser.update(self)
lib/matplotlib/cbook.py
  [bridge] L1940 _setattr_cm(obj, **kwargs)
    called by: FigureCanvasQT.draw, Colorbar._mesh, RendererBase._draw_disabled
lib/matplotlib/backends/backend_svg.py
  [bridge] L663 RendererSVG.open_group(self, s, gid=None)
    called by: SubFigure.draw, Figure.draw, Tick.draw
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
