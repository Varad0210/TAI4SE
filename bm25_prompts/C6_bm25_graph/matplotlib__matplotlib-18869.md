# matplotlib__matplotlib-18869 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `lib/matplotlib/__init__.py` |
| Gold in BM25 view | ✅ #1 of 35 files |
| View tokens | 3711 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `lib/matplotlib/__init__.py` |
| SWE-agent `none` | ✅ | submitted | 7 | `lib/matplotlib/__init__.py` |
| SWE-agent `mask` | ✅ | submitted | 7 | `lib/matplotlib/__init__.py` |
| SWE-agent `custom` | ✅ | submitted | 9 | `lib/matplotlib/__init__.py` |

## Issue

```text
Add easily comparable version info to toplevel
<!--
Welcome! Thanks for thinking of a way to improve Matplotlib.


Before creating a new feature request please search the issues for relevant feature requests.
-->

### Problem

Currently matplotlib only exposes `__version__`.  For quick version checks, exposing either a `version_info` tuple (which can be compared with other tuples) or a `LooseVersion` instance (which can be properly compared with other strings) would be a small usability improvement.

(In practice I guess boring string comparisons will work just fine until we hit mpl 3.10 or 4.10 which is unlikely to happen soon, but that feels quite dirty :))
<!--
Provide a clear and concise description of the problem this feature will solve. 

For example:
* I'm always frustrated when [...] because [...]
* I would like it if [...] happened when I [...] because [...]
* Here is a sample image of what I am asking for [...]
-->

### Proposed Solution

I guess I slightly prefer `LooseVersion`, but exposing just a `version_info` tuple is much more common in other packages (and perhaps simpler to understand).  The hardest(?) part is probably just bikeshedding this point :-)
<!-- Provide a clear and concise description of a way to accomplish what you want. For example:

* Add an option so that when [...]  [...] will happen
 -->

### Additional context and prior art

`version_info` is a pretty common thing (citation needed).
<!-- Add any other context or screenshots about the feature request here. You can also include links to examples of other programs that have something similar to your request. For example:

* Another project [...] solved this by [...]
-->


```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] lib/matplotlib/__init__.py  ◀ GOLD
  L258 _get_executable_info(name)  ◀ GOLD
    called by: TexManager.make_png  ◀ GOLD
  L133 __getattr__(name)  ◀ GOLD
  L724 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)  ◀ GOLD
    calls: warn_deprecated  ◀ GOLD
  L154 _check_versions()  ◀ GOLD
  [bridge] L1303 _preprocess_data(func=None, *, replace_names=None, label_namer=None)  ◀ GOLD
    called by: Axes.imshow, Axes.pcolormesh, Axes.pcolorfast  ◀ GOLD
[#2] lib/matplotlib/axes/_axes.py
  L2060 Axes.step(self, x, y, *args, where='pre', data=None, **kwargs)
    calls: Axes.plot
  L1383 Axes.plot(self, *args, scalex=True, scaley=True, data=None, **kwargs)
    calls: _AxesBase._request_autoscale_view
    called by: Axes.step, MemleakTest.__call__
  L5289 Axes.imshow(self, X, cmap=None, norm=None, aspect=None, interpolation=None, alpha=None, vmin=None, vmax=None, origin=None, extent=None, *, filternorm=True, filterrad=4.0, resample=None, url=None, **kwargs)
    calls: _preprocess_data, ScalarMappable._scale_norm
    called by: MemleakTest.__call__
  L5878 Axes.pcolormesh(self, *args, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, shading=None, antialiased=False, **kwargs)
    calls: _AxesBase._request_autoscale_view, _preprocess_data
    called by: Axes.hist2d
  L6108 Axes.pcolorfast(self, *args, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, **kwargs)
    calls: _AxesBase._request_autoscale_view, _preprocess_data, _AxesBase.add_collection
  L187 Axes.legend(self, *args, **kwargs)
    called by: run_memleak_test
  L4245 Axes.scatter(self, x, y, s=None, c=None, marker=None, cmap=None, norm=None, vmin=None, vmax=None, alpha=None, linewidths=None, *, edgecolors=None, plotnonfinite=False, **kwargs)
    calls: _combine_masks, _AxesBase.set_xmargin, _AxesBase.set_ymargin
  L5629 Axes.pcolor(self, *args, shading=None, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, **kwargs)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop, _AxesBase._request_autoscale_view
  L818 Axes.axline(self, xy1, xy2=None, *, slope=None, **kwargs)
    calls: _AxesBase._request_autoscale_view
  L4092 Axes._parse_scatter_color_args(c, edgecolors, kwargs, xsize, get_next_color_func)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
    called by: Axes.scatter
  L2702 Axes.broken_barh(self, xranges, yrange, **kwargs)
    calls: Axes._convert_dx, _AxesBase._request_autoscale_view, _preprocess_data
  L5012 Axes.fill(self, *args, data=None, **kwargs)
    calls: _AxesBase._request_autoscale_view
    called by: Axes.hist
  L6891 Axes.hist2d(self, x, y, bins=10, range=None, density=False, weights=None, cmin=None, cmax=None, **kwargs)
    calls: Axes.pcolormesh, _preprocess_data
  L6351 Axes.hist(self, x, bins=None, range=None, density=False, weights=None, cumulative=False, bottom=None, histtype='bar', align='mid', orientation='vertical', rwidth=None, log=False, color=None, label=None, stacked=False, **kwargs)
    calls: Axes.fill, _preprocess_data
  L2138 Axes._convert_dx(dx, x0, xconv, convert)
    called by: Axes.broken_barh
[#3] lib/matplotlib/testing/decorators.py
  L279 image_comparison(baseline_images, extensions=None, tol=0, freetype_version=None, remove_text=False, savefig_kwarg=None, style=('classic', '_classic_test_patch'))
    calls: _pytest_image_comparison
  L204 _pytest_image_comparison(baseline_images, extensions, tol, freetype_version, remove_text, savefig_kwargs, style)
    called by: image_comparison
  L48 cleanup(style=None)
[#4] lib/matplotlib/figure.py
  L2784 Figure.__getstate__(self)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
  L649 FigureBase.add_subplot(self, *args, **kwargs)
    called by: subplot, axes, Sankey.__init__
  L2267 Figure.show(self, warn=True)
    calls: warn_external
  L941 FigureBase.legend(self, *args, **kwargs)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
    called by: run_memleak_test
  L1658 FigureBase.subplot_mosaic(self, mosaic, *, sharex=False, sharey=False, subplot_kw=None, gridspec_kw=None, empty_sentinel='.')
    calls: FigureBase.add_subplot, Sankey.add
    called by: subplot_mosaic
  L3160 figaspect(arg)
    called by: matshow
  L1393 FigureBase.subfigures(self, nrows=1, ncols=1, squeeze=True, wspace=None, hspace=None, width_ratios=None, height_ratios=None, **kwargs)
  L2843 Figure.savefig(self, fname, *, transparent=None, **kwargs)
    called by: imsave, MemleakTest.__call__, run_memleak_test
  L2968 Figure.ginput(self, n=1, timeout=30, show_clicks=True, mouse_add=MouseButton.LEFT, mouse_pop=MouseButton.RIGHT, mouse_stop=MouseButton.MIDDLE)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
  L2810 Figure.__setstate__(self, state)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop, warn_external
[#5] lib/matplotlib/pyplot.py
  L1090 subplot(*args, **kwargs)
    calls: FigureBase.add_subplot, GraphicsContextPdf.pop, BlockingMouseInput.pop
  L971 axes(arg=None, **kwargs)
    calls: FigureBase.add_subplot
  L586 xkcd(scale=1, length=100, randomness=2)
  L663 figure(num=None, figsize=None, dpi=None, facecolor=None, edgecolor=None, frameon=True, FigureClass=Figure, clear=False, **kwargs)
    called by: Sankey.__init__, matshow, subplots
  L2386 matshow(A, fignum=None, **kwargs)
    calls: figure, figaspect
  L1292 subplots(nrows=1, ncols=1, *, sharex=False, sharey=False, squeeze=True, subplot_kw=None, gridspec_kw=None, **fig_kw)
    calls: figure
    called by: run_memleak_test
  L154 uninstall_repl_displayhook()
  L1433 subplot_mosaic(mosaic, *, sharex=False, sharey=False, subplot_kw=None, gridspec_kw=None, empty_sentinel='.', **fig_kw)
    calls: figure, FigureBase.subplot_mosaic
  L321 show(*args, **kwargs)
[#6] lib/matplotlib/markers.py
  L447 MarkerStyle._set_pixel(self)
[#7] lib/matplotlib/cbook/__init__.py
  L861 delete_masked_points(*args)
  L938 _combine_masks(*args)
    called by: Axes.scatter
  L1706 _lock_path(path)
  L1973 _setattr_cm(obj, **kwargs)
    called by: Animation.save
[#8] lib/matplotlib/artist.py
  L1212 Artist.get_cursor_data(self, event)
  L542 Artist.set_picker(self, picker)
  L507 Artist.pick(self, mouseevent)
[#9] doc/sphinxext/missing_references.py
  L85 get_location(node, app)
[#10] lib/matplotlib/backends/backend_pdf.py
  L138 _create_pdf_info_dict(backend, metadata)
    calls: warn_external
    called by: PdfFile.__init__
  L613 PdfFile.__init__(self, filename, metadata=None)
    calls: _create_pdf_info_dict
  [bridge] L2460 GraphicsContextPdf.pop(self)
    called by: Figure.__getstate__, subplot, Axes.scatter
[#11] lib/matplotlib/transforms.py
  L1386 Transform.__sub__(self, other)
  L154 TransformNode.__deepcopy__(self, memo)
  L180 TransformNode._invalidate_internal(self, value, invalidating_node)
  L2468 composite_transform_factory(a, b)
  L142 TransformNode.__copy__(self)
[#12] lib/matplotlib/backend_bases.py
  L2779 FigureManagerBase.show(self)
  L457 RendererBase.draw_image(self, gc, x, y, im, transform=None)
  L3161 NavigationToolbar2.release_zoom(self, event)
  L1574 _is_non_interactive_terminal_ipython(ip)
  L2054 FigureCanvasBase._set_device_pixel_ratio(self, ratio)
  L1161 TimerBase.remove_callback(self, func, *args, **kwargs)
    calls: warn_deprecated, GraphicsContextPdf.pop, BlockingMouseInput.pop
[#13] lib/matplotlib/lines.py
  L533 Line2D.set_markevery(self, every)
[#14] tools/github_stats.py
  L63 issues_closed_since(period=timedelta(days=365), project='matplotlib/matplotlib', pulls=False)
  L50 split_pulls(all_issues, project='matplotlib/matplotlib')
[#15] lib/mpl_toolkits/mplot3d/axes3d.py
  L1692 Axes3D._generate_normals(self, polygons)
    called by: Axes3D.voxels
  L1772 Axes3D.plot_wireframe(self, X, Y, Z, *args, **kwargs)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop, _AxesBase.add_collection
  L2697 Axes3D.voxels(self, *args, facecolors=None, edgecolors=None, shade=True, lightsource=None, **kwargs)
    calls: Axes3D._generate_normals
[#16] lib/matplotlib/_api/deprecation.py
  L66 warn_deprecated(since, *, message='', name='', alternative='', pending=False, obj_type='', addendum='', removal='')
    called by: _rc_params_in_file, imread, TimerBase.remove_callback
  L122 deprecated(since, *, message='', name='', alternative='', pending=False, obj_type=None, addendum='', removal='')
    calls: warn_deprecated
[#17] lib/matplotlib/rcsetup.py
  L724 validate_cycler(s)
[#18] lib/matplotlib/path.py
  L493 Path.contains_point(self, point, transform=None, radius=0.0)
  L543 Path.contains_points(self, points, transform=None, radius=0.0)
[#19] lib/matplotlib/collections.py
  L232 Collection.get_datalim(self, transData)
    called by: _AxesBase.add_collection
  [bridge] L2034 QuadMesh.set_array(self, A)
    calls: warn_deprecated
    called by: Axes.pcolormesh, Axes.scatter
[#20] lib/matplotlib/texmanager.py
  L257 TexManager.make_png(self, tex, fontsize, dpi)
    calls: _get_executable_info
[#21] lib/matplotlib/image.py
  L1534 imsave(fname, arr, vmin=None, vmax=None, cmap=None, format=None, origin=None, dpi=100, *, metadata=None, pil_kwargs=None)
    calls: Animation.save, Figure.savefig
    called by: FigureCanvasAgg.print_png
  L1440 imread(fname, format=None)
    calls: warn_deprecated
[#22] lib/matplotlib/axes/_base.py
  L2617 _AxesBase.set_xmargin(self, m)
    calls: _AxesBase._request_autoscale_view
    called by: Axes.scatter
  L2640 _AxesBase.set_ymargin(self, m)
    calls: _AxesBase._request_autoscale_view
    called by: Axes.scatter
  L1735 _AxesBase.set_box_aspect(self, aspect=None)
  L2596 _AxesBase.use_sticky_edges(self)
  L354 _process_plot_var_args._makefill(self, x, y, kw, kwargs)
    calls: Sankey.add, GraphicsContextPdf.pop, BlockingMouseInput.pop
  [bridge] L786 _AxesBase._request_autoscale_view(self, tight=None, **kwargs)
    called by: Axes.plot, Axes.pcolormesh, Axes.pcolorfast
  [bridge] L2223 _AxesBase.add_collection(self, collection, autolim=True)
    calls: Collection.get_datalim
    called by: Axes.pcolormesh, Axes.pcolorfast
[#23] lib/matplotlib/_api/__init__.py
  L192 select_matching_signature(funcs, *args, **kwargs)
  [bridge] L244 warn_external(message, category=None)
    called by: subplot, _create_pdf_info_dict, warn_deprecated
[#24] lib/matplotlib/quiver.py
  L1016 Barbs._make_barbs(self, u, v, nflags, nbarbs, half_barb, empty_flag, length, pivot, sizes, fill_empty, flip)
[#25] lib/matplotlib/blocking_input.py
  L40 BlockingInput.on_event(self, event)
  [bridge] L234 BlockingMouseInput.pop(self, event, index=-1)
    called by: Figure.__getstate__, subplot, Axes.scatter
[#26] lib/matplotlib/sankey.py
  L42 Sankey.__init__(self, ax=None, scale=1.0, unit='', format='%G', gap=0.25, radius=0.1, shoulder=0.03, offset=0.15, head_angle=100, margin=0.4, tolerance=1e-06, **kwargs)
    calls: FigureBase.add_subplot, figure, Sankey.add
  L355 Sankey.add(self, patchlabel='', flows=None, orientations=None, labels='', trunklength=1.0, pathlengths=0.25, prior=None, connect=(0, 0), rotation=0, **kwargs)
    called by: Sankey.__init__, FigureBase.subplot_mosaic, _process_plot_var_args._makefill
  L785 Sankey.finish(self)
[#27] lib/mpl_toolkits/axes_grid1/inset_locator.py
  L496 zoomed_inset_axes(parent_axes, zoom, loc='upper right', bbox_to_anchor=None, bbox_transform=None, axes_class=None, axes_kwargs=None, borderpad=0.5)
  L356 inset_axes(parent_axes, width, height, loc='upper right', bbox_to_anchor=None, bbox_transform=None, axes_class=None, axes_kwargs=None, borderpad=0.5)
    calls: warn_external
[#28] lib/matplotlib/contour.py
  L1221 ContourSet._process_colors(self)
    calls: QuadMesh.set_array
  L1111 ContourSet._autolev(self, N)
[#29] lib/matplotlib/ticker.py
  L1990 MaxNLocator.__init__(self, nbins=None, **kwargs)
  L635 ScalarFormatter.set_powerlimits(self, lims)
[#30] lib/matplotlib/_cm.py
  L66 cubehelix(gamma=1.0, s=0.5, r=-1.5, h=1.0)
[#31] lib/matplotlib/animation.py
  L922 Animation.save(self, filename, writer=None, fps=None, dpi=None, codec=None, bitrate=None, extra_args=None, metadata=None, extra_anim=None, savefig_kwargs=None, *, progress_callback=None)
    calls: _setattr_cm, GraphicsContextPdf.pop
    called by: imsave
[#32] lib/matplotlib/colors.py
  L849 LinearSegmentedColormap.__init__(self, name, segmentdata, N=256, gamma=1.0)
  L2155 LightSource.shade_rgb(self, rgb, elevation, fraction=1.0, blend_mode='hsv', vert_exag=1, dx=1, dy=1, **kwargs)
[#33] lib/matplotlib/backends/backend_agg.py
  L443 FigureCanvasAgg.print_png(self, filename_or_obj, *args, metadata=None, pil_kwargs=None)
    calls: imsave
[#34] tools/memleak.py
  [bridge] L92 MemleakTest.__call__(self)
    calls: Axes.plot, Axes.imshow, FigureBase.add_subplot
  [bridge] L15 run_memleak_test(bench, iterations, report)
    calls: Axes.plot, Axes.legend, FigureBase.legend
[#35] lib/matplotlib/cm.py
  [bridge] L268 ScalarMappable._scale_norm(self, norm, vmin, vmax)
    called by: Axes.imshow, Axes.pcolormesh, Axes.pcolorfast
```

## Pure 10k model response

```text
REASONING: The issue is about adding version information to the top-level of the matplotlib package. This involves modifying the `__init__.py` file, which is the entry point for the package and where the `__version__` attribute is defined.

FILES:
lib/matplotlib/__init__.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Add easily comparable version info to toplevel
<!--
Welcome! Thanks for thinking of a way to improve Matplotlib.


Before creating a new feature request please search the issues for relevant feature requests.
-->

### Problem

Currently matplotlib only exposes `__version__`.  For quick version checks, exposing either a `version_info` tuple (which can be compared with other tuples) or a `LooseVersion` instance (which can be properly compared with other strings) would be a small usability improvement.

(In practice I guess boring string comparisons will work just fine until we hit mpl 3.10 or 4.10 which is unlikely to happen soon, but that feels quite dirty :))
<!--
Provide a clear and concise description of the problem this feature will solve. 

For example:
* I'm always frustrated when [...] because [...]
* I would like it if [...] happened when I [...] because [...]
* Here is a sample image of what I am asking for [...]
-->

### Proposed Solution

I guess I slightly prefer `LooseVersion`, but exposing just a `version_info` tuple is much more common in other packages (and perhaps simpler to understand).  The hardest(?) part is probably just bikeshedding this point :-)
<!-- Provide a clear and concise description of a way to accomplish what you want. For example:

* Add an option so that when [...]  [...] will happen
 -->

### Additional context and prior art

`version_info` is a pretty common thing (citation needed).
<!-- Add any other context or screenshots about the feature request here. You can also include links to examples of other programs that have something similar to your request. For example:

* Another project [...] solved this by [...]
-->


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
lib/matplotlib/__init__.py
  L258 _get_executable_info(name)
    called by: TexManager.make_png
  L133 __getattr__(name)
  L724 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
    calls: warn_deprecated
  L154 _check_versions()
  [bridge] L1303 _preprocess_data(func=None, *, replace_names=None, label_namer=None)
    called by: Axes.imshow, Axes.pcolormesh, Axes.pcolorfast
lib/matplotlib/axes/_axes.py
  L2060 Axes.step(self, x, y, *args, where='pre', data=None, **kwargs)
    calls: Axes.plot
  L1383 Axes.plot(self, *args, scalex=True, scaley=True, data=None, **kwargs)
    calls: _AxesBase._request_autoscale_view
    called by: Axes.step, MemleakTest.__call__
  L5289 Axes.imshow(self, X, cmap=None, norm=None, aspect=None, interpolation=None, alpha=None, vmin=None, vmax=None, origin=None, extent=None, *, filternorm=True, filterrad=4.0, resample=None, url=None, **kwargs)
    calls: _preprocess_data, ScalarMappable._scale_norm
    called by: MemleakTest.__call__
  L5878 Axes.pcolormesh(self, *args, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, shading=None, antialiased=False, **kwargs)
    calls: _AxesBase._request_autoscale_view, _preprocess_data
    called by: Axes.hist2d
  L6108 Axes.pcolorfast(self, *args, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, **kwargs)
    calls: _AxesBase._request_autoscale_view, _preprocess_data, _AxesBase.add_collection
  L187 Axes.legend(self, *args, **kwargs)
    called by: run_memleak_test
  L4245 Axes.scatter(self, x, y, s=None, c=None, marker=None, cmap=None, norm=None, vmin=None, vmax=None, alpha=None, linewidths=None, *, edgecolors=None, plotnonfinite=False, **kwargs)
    calls: _combine_masks, _AxesBase.set_xmargin, _AxesBase.set_ymargin
  L5629 Axes.pcolor(self, *args, shading=None, alpha=None, norm=None, cmap=None, vmin=None, vmax=None, **kwargs)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop, _AxesBase._request_autoscale_view
  L818 Axes.axline(self, xy1, xy2=None, *, slope=None, **kwargs)
    calls: _AxesBase._request_autoscale_view
  L4092 Axes._parse_scatter_color_args(c, edgecolors, kwargs, xsize, get_next_color_func)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
    called by: Axes.scatter
  L2702 Axes.broken_barh(self, xranges, yrange, **kwargs)
    calls: Axes._convert_dx, _AxesBase._request_autoscale_view, _preprocess_data
  L5012 Axes.fill(self, *args, data=None, **kwargs)
    calls: _AxesBase._request_autoscale_view
    called by: Axes.hist
  L6891 Axes.hist2d(self, x, y, bins=10, range=None, density=False, weights=None, cmin=None, cmax=None, **kwargs)
    calls: Axes.pcolormesh, _preprocess_data
  L6351 Axes.hist(self, x, bins=None, range=None, density=False, weights=None, cumulative=False, bottom=None, histtype='bar', align='mid', orientation='vertical', rwidth=None, log=False, color=None, label=None, stacked=False, **kwargs)
    calls: Axes.fill, _preprocess_data
  L2138 Axes._convert_dx(dx, x0, xconv, convert)
    called by: Axes.broken_barh
lib/matplotlib/testing/decorators.py
  L279 image_comparison(baseline_images, extensions=None, tol=0, freetype_version=None, remove_text=False, savefig_kwarg=None, style=('classic', '_classic_test_patch'))
    calls: _pytest_image_comparison
  L204 _pytest_image_comparison(baseline_images, extensions, tol, freetype_version, remove_text, savefig_kwargs, style)
    called by: image_comparison
  L48 cleanup(style=None)
lib/matplotlib/figure.py
  L2784 Figure.__getstate__(self)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
  L649 FigureBase.add_subplot(self, *args, **kwargs)
    called by: subplot, axes, Sankey.__init__
  L2267 Figure.show(self, warn=True)
    calls: warn_external
  L941 FigureBase.legend(self, *args, **kwargs)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
    called by: run_memleak_test
  L1658 FigureBase.subplot_mosaic(self, mosaic, *, sharex=False, sharey=False, subplot_kw=None, gridspec_kw=None, empty_sentinel='.')
    calls: FigureBase.add_subplot, Sankey.add
    called by: subplot_mosaic
  L3160 figaspect(arg)
    called by: matshow
  L1393 FigureBase.subfigures(self, nrows=1, ncols=1, squeeze=True, wspace=None, hspace=None, width_ratios=None, height_ratios=None, **kwargs)
  L2843 Figure.savefig(self, fname, *, transparent=None, **kwargs)
    called by: imsave, MemleakTest.__call__, run_memleak_test
  L2968 Figure.ginput(self, n=1, timeout=30, show_clicks=True, mouse_add=MouseButton.LEFT, mouse_pop=MouseButton.RIGHT, mouse_stop=MouseButton.MIDDLE)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
  L2810 Figure.__setstate__(self, state)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop, warn_external
lib/matplotlib/pyplot.py
  L1090 subplot(*args, **kwargs)
    calls: FigureBase.add_subplot, GraphicsContextPdf.pop, BlockingMouseInput.pop
  L971 axes(arg=None, **kwargs)
    calls: FigureBase.add_subplot
  L586 xkcd(scale=1, length=100, randomness=2)
  L663 figure(num=None, figsize=None, dpi=None, facecolor=None, edgecolor=None, frameon=True, FigureClass=Figure, clear=False, **kwargs)
    called by: Sankey.__init__, matshow, subplots
  L2386 matshow(A, fignum=None, **kwargs)
    calls: figure, figaspect
  L1292 subplots(nrows=1, ncols=1, *, sharex=False, sharey=False, squeeze=True, subplot_kw=None, gridspec_kw=None, **fig_kw)
    calls: figure
    called by: run_memleak_test
  L154 uninstall_repl_displayhook()
  L1433 subplot_mosaic(mosaic, *, sharex=False, sharey=False, subplot_kw=None, gridspec_kw=None, empty_sentinel='.', **fig_kw)
    calls: figure, FigureBase.subplot_mosaic
  L321 show(*args, **kwargs)
lib/matplotlib/markers.py
  L447 MarkerStyle._set_pixel(self)
lib/matplotlib/cbook/__init__.py
  L861 delete_masked_points(*args)
  L938 _combine_masks(*args)
    called by: Axes.scatter
  L1706 _lock_path(path)
  L1973 _setattr_cm(obj, **kwargs)
    called by: Animation.save
lib/matplotlib/artist.py
  L1212 Artist.get_cursor_data(self, event)
  L542 Artist.set_picker(self, picker)
  L507 Artist.pick(self, mouseevent)
doc/sphinxext/missing_references.py
  L85 get_location(node, app)
lib/matplotlib/backends/backend_pdf.py
  L138 _create_pdf_info_dict(backend, metadata)
    calls: warn_external
    called by: PdfFile.__init__
  L613 PdfFile.__init__(self, filename, metadata=None)
    calls: _create_pdf_info_dict
  [bridge] L2460 GraphicsContextPdf.pop(self)
    called by: Figure.__getstate__, subplot, Axes.scatter
lib/matplotlib/transforms.py
  L1386 Transform.__sub__(self, other)
  L154 TransformNode.__deepcopy__(self, memo)
  L180 TransformNode._invalidate_internal(self, value, invalidating_node)
  L2468 composite_transform_factory(a, b)
  L142 TransformNode.__copy__(self)
lib/matplotlib/backend_bases.py
  L2779 FigureManagerBase.show(self)
  L457 RendererBase.draw_image(self, gc, x, y, im, transform=None)
  L3161 NavigationToolbar2.release_zoom(self, event)
  L1574 _is_non_interactive_terminal_ipython(ip)
  L2054 FigureCanvasBase._set_device_pixel_ratio(self, ratio)
  L1161 TimerBase.remove_callback(self, func, *args, **kwargs)
    calls: warn_deprecated, GraphicsContextPdf.pop, BlockingMouseInput.pop
lib/matplotlib/lines.py
  L533 Line2D.set_markevery(self, every)
tools/github_stats.py
  L63 issues_closed_since(period=timedelta(days=365), project='matplotlib/matplotlib', pulls=False)
  L50 split_pulls(all_issues, project='matplotlib/matplotlib')
lib/mpl_toolkits/mplot3d/axes3d.py
  L1692 Axes3D._generate_normals(self, polygons)
    called by: Axes3D.voxels
  L1772 Axes3D.plot_wireframe(self, X, Y, Z, *args, **kwargs)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop, _AxesBase.add_collection
  L2697 Axes3D.voxels(self, *args, facecolors=None, edgecolors=None, shade=True, lightsource=None, **kwargs)
    calls: Axes3D._generate_normals
lib/matplotlib/_api/deprecation.py
  L66 warn_deprecated(since, *, message='', name='', alternative='', pending=False, obj_type='', addendum='', removal='')
    called by: _rc_params_in_file, imread, TimerBase.remove_callback
  L122 deprecated(since, *, message='', name='', alternative='', pending=False, obj_type=None, addendum='', removal='')
    calls: warn_deprecated
lib/matplotlib/rcsetup.py
  L724 validate_cycler(s)
lib/matplotlib/path.py
  L493 Path.contains_point(self, point, transform=None, radius=0.0)
  L543 Path.contains_points(self, points, transform=None, radius=0.0)
lib/matplotlib/collections.py
  L232 Collection.get_datalim(self, transData)
    called by: _AxesBase.add_collection
  [bridge] L2034 QuadMesh.set_array(self, A)
    calls: warn_deprecated
    called by: Axes.pcolormesh, Axes.scatter
lib/matplotlib/texmanager.py
  L257 TexManager.make_png(self, tex, fontsize, dpi)
    calls: _get_executable_info
lib/matplotlib/image.py
  L1534 imsave(fname, arr, vmin=None, vmax=None, cmap=None, format=None, origin=None, dpi=100, *, metadata=None, pil_kwargs=None)
    calls: Animation.save, Figure.savefig
    called by: FigureCanvasAgg.print_png
  L1440 imread(fname, format=None)
    calls: warn_deprecated
lib/matplotlib/axes/_base.py
  L2617 _AxesBase.set_xmargin(self, m)
    calls: _AxesBase._request_autoscale_view
    called by: Axes.scatter
  L2640 _AxesBase.set_ymargin(self, m)
    calls: _AxesBase._request_autoscale_view
    called by: Axes.scatter
  L1735 _AxesBase.set_box_aspect(self, aspect=None)
  L2596 _AxesBase.use_sticky_edges(self)
  L354 _process_plot_var_args._makefill(self, x, y, kw, kwargs)
    calls: Sankey.add, GraphicsContextPdf.pop, BlockingMouseInput.pop
  [bridge] L786 _AxesBase._request_autoscale_view(self, tight=None, **kwargs)
    called by: Axes.plot, Axes.pcolormesh, Axes.pcolorfast
  [bridge] L2223 _AxesBase.add_collection(self, collection, autolim=True)
    calls: Collection.get_datalim
    called by: Axes.pcolormesh, Axes.pcolorfast
lib/matplotlib/_api/__init__.py
  L192 select_matching_signature(funcs, *args, **kwargs)
  [bridge] L244 warn_external(message, category=None)
    called by: subplot, _create_pdf_info_dict, warn_deprecated
lib/matplotlib/quiver.py
  L1016 Barbs._make_barbs(self, u, v, nflags, nbarbs, half_barb, empty_flag, length, pivot, sizes, fill_empty, flip)
lib/matplotlib/blocking_input.py
  L40 BlockingInput.on_event(self, event)
  [bridge] L234 BlockingMouseInput.pop(self, event, index=-1)
    called by: Figure.__getstate__, subplot, Axes.scatter
lib/matplotlib/sankey.py
  L42 Sankey.__init__(self, ax=None, scale=1.0, unit='', format='%G', gap=0.25, radius=0.1, shoulder=0.03, offset=0.15, head_angle=100, margin=0.4, tolerance=1e-06, **kwargs)
    calls: FigureBase.add_subplot, figure, Sankey.add
  L355 Sankey.add(self, patchlabel='', flows=None, orientations=None, labels='', trunklength=1.0, pathlengths=0.25, prior=None, connect=(0, 0), rotation=0, **kwargs)
    called by: Sankey.__init__, FigureBase.subplot_mosaic, _process_plot_var_args._makefill
  L785 Sankey.finish(self)
lib/mpl_toolkits/axes_grid1/inset_locator.py
  L496 zoomed_inset_axes(parent_axes, zoom, loc='upper right', bbox_to_anchor=None, bbox_transform=None, axes_class=None, axes_kwargs=None, borderpad=0.5)
  L356 inset_axes(parent_axes, width, height, loc='upper right', bbox_to_anchor=None, bbox_transform=None, axes_class=None, axes_kwargs=None, borderpad=0.5)
    calls: warn_external
lib/matplotlib/contour.py
  L1221 ContourSet._process_colors(self)
    calls: QuadMesh.set_array
  L1111 ContourSet._autolev(self, N)
lib/matplotlib/ticker.py
  L1990 MaxNLocator.__init__(self, nbins=None, **kwargs)
  L635 ScalarFormatter.set_powerlimits(self, lims)
lib/matplotlib/_cm.py
  L66 cubehelix(gamma=1.0, s=0.5, r=-1.5, h=1.0)
lib/matplotlib/animation.py
  L922 Animation.save(self, filename, writer=None, fps=None, dpi=None, codec=None, bitrate=None, extra_args=None, metadata=None, extra_anim=None, savefig_kwargs=None, *, progress_callback=None)
    calls: _setattr_cm, GraphicsContextPdf.pop
    called by: imsave
lib/matplotlib/colors.py
  L849 LinearSegmentedColormap.__init__(self, name, segmentdata, N=256, gamma=1.0)
  L2155 LightSource.shade_rgb(self, rgb, elevation, fraction=1.0, blend_mode='hsv', vert_exag=1, dx=1, dy=1, **kwargs)
lib/matplotlib/backends/backend_agg.py
  L443 FigureCanvasAgg.print_png(self, filename_or_obj, *args, metadata=None, pil_kwargs=None)
    calls: imsave
tools/memleak.py
  [bridge] L92 MemleakTest.__call__(self)
    calls: Axes.plot, Axes.imshow, FigureBase.add_subplot
  [bridge] L15 run_memleak_test(bench, iterations, report)
    calls: Axes.plot, Axes.legend, FigureBase.legend
lib/matplotlib/cm.py
  [bridge] L268 ScalarMappable._scale_norm(self, norm, vmin, vmax)
    called by: Axes.imshow, Axes.pcolormesh, Axes.pcolorfast
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
