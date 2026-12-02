# matplotlib__matplotlib-23563 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `lib/mpl_toolkits/mplot3d/art3d.py` |
| Gold in BM25 view | ✅ #1 of 30 files |
| View tokens | 4271 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `lib/mpl_toolkits/mplot3d/art3d.py`, `lib/mpl_toolkits/mplot3d/axes3d.py`, `lib/matplotlib/artist.py` (+7) |
| SWE-agent `none` | ✅ | submitted | 9 | `lib/mpl_toolkits/mplot3d/art3d.py` |
| SWE-agent `mask` | ✅ | submitted | 14 | `lib/mpl_toolkits/mplot3d/art3d.py` |
| SWE-agent `custom` | ✅ | submitted | 22 | `lib/mpl_toolkits/mplot3d/art3d.py` |

## Issue

````text
[Bug]: 'Line3D' object has no attribute '_verts3d'
### Bug summary

I use matplotlib 3D to visualize some lines in 3D. When I first run the following code, the code can run right. But, if I give `x_s_0[n]` a numpy array, it will report the error 'input operand has more dimensions than allowed by the axis remapping'. The point is when next I give  `x_s_0[n]` and other variables an int number, the AttributeError: 'Line3D' object has no attribute '_verts3d' will appear and can not be fixed whatever I change the variables or delete them. The error can be only fixed when I restart the kernel of ipython console. I don't know why it happens, so I come here for help.

### Code for reproduction

```python
x_s_0 = np.array(['my int number list'])
x_e_0 = np.array(['my int number list'])
y_s_0 = np.array(['my int number list'])
y_e_0 = np.array(['my int number list'])
z_s_0 = np.array(['my int number list'])
z_e_0 = np.array(['my int number list'])

fig = plt.figure()
        ax = fig.gca(projection='3d')
        ax.view_init(elev=90, azim=0)
        ax.set_zlim3d(-10, 10)
        clr_list = 'r-'

        for n in range(np.size(z_s_0, axis=0)):
            ax.plot([int(x_s_0[n]), int(x_e_0[n])],
                    [int(y_s_0[n]), int(y_e_0[n])],
                    [int(z_s_0[n]), int(z_e_0[n])], clr_list)

        plt.xlabel('x')
        plt.ylabel('y')
        # ax.zlabel('z')
        plt.title('90-0')
        plt.show()
```


### Actual outcome

Traceback (most recent call last):
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/IPython/core/interactiveshell.py", line 3444, in run_code
    exec(code_obj, self.user_global_ns, self.user_ns)
  File "<ipython-input-80-e04907066a16>", line 20, in <module>
    plt.show()
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/pyplot.py", line 368, in show
    return _backend_mod.show(*args, **kwargs)
  File "/home/hanyaning/.pycharm_helpers/pycharm_matplotlib_backend/backend_interagg.py", line 29, in __call__
    manager.show(**kwargs)
  File "/home/hanyaning/.pycharm_helpers/pycharm_matplotlib_backend/backend_interagg.py", line 112, in show
    self.canvas.show()
  File "/home/hanyaning/.pycharm_helpers/pycharm_matplotlib_backend/backend_interagg.py", line 68, in show
    FigureCanvasAgg.draw(self)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/backends/backend_agg.py", line 436, in draw
    self.figure.draw(self.renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 73, in draw_wrapper
    result = draw(artist, renderer, *args, **kwargs)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 50, in draw_wrapper
    return draw(artist, renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/figure.py", line 2803, in draw
    mimage._draw_list_compositing_images(
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/image.py", line 132, in _draw_list_compositing_images
    a.draw(renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 50, in draw_wrapper
    return draw(artist, renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/mpl_toolkits/mplot3d/axes3d.py", line 469, in draw
    super().draw(renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 50, in draw_wrapper
    return draw(artist, renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/axes/_base.py", line 3082, in draw
    mimage._draw_list_compositing_images(
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/image.py", line 132, in _draw_list_compositing_images
    a.draw(renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 50, in draw_wrapper
    return draw(artist, renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/mpl_toolkits/mplot3d/art3d.py", line 215, in draw
    xs3d, ys3d, zs3d = self._verts3d
AttributeError: 'Line3D' object has no attribute '_verts3d'

### Expected outcome

Some 3D lines

### Additional information

_No response_

### Operating system

Local: windows + pycharm, Remote: Ubuntu 20.04

### Matplotlib Version

3.5.0

### Matplotlib Backend

module://backend_interagg

### Python version

3.8.12

### Jupyter version

_No response_

### Installation

pip

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] lib/mpl_toolkits/mplot3d/art3d.py  ◀ GOLD
  L213 Line3D.draw(self, renderer)  ◀ GOLD
  L178 Line3D.set_data_3d(self, *args)  ◀ GOLD
  L164 Line3D.__init__(self, xs, ys, zs, *args, **kwargs)  ◀ GOLD
  L684 Poly3DCollection.__init__(self, verts, *args, zsort='average', **kwargs)  ◀ GOLD
  L171 Line3D.set_3d_properties(self, zs=0, zdir='z')  ◀ GOLD
    called by: line_2d_to_3d, patch_collection_2d_to_3d, patch_2d_to_3d  ◀ GOLD
  L221 line_2d_to_3d(line, zs=0, zdir='z')  ◀ GOLD
    calls: Line3D.set_3d_properties  ◀ GOLD
    called by: Axes3D.plot, Axes3D.errorbar  ◀ GOLD
  L201 Line3D.get_data_3d(self)  ◀ GOLD
  L496 Path3DCollection.__init__(self, *args, zs=0, zdir='z', depthshade=True, **kwargs)  ◀ GOLD
    calls: Path3DCollection.set_3d_properties  ◀ GOLD
  L135 Text3D.draw(self, renderer)  ◀ GOLD
  L517 Path3DCollection.draw(self, renderer)  ◀ GOLD
  L252 _path_to_3d_segment_with_codes(path, zs=0, zdir='z')  ◀ GOLD
    calls: juggle_axes  ◀ GOLD
    called by: _paths_to_3d_segments_with_codes  ◀ GOLD
  L315 line_collection_2d_to_3d(col, zs=0, zdir='z')  ◀ GOLD
    calls: _paths_to_3d_segments, Line3DCollection.set_segments  ◀ GOLD
    called by: Axes3D.add_collection3d  ◀ GOLD
  L299 Line3DCollection.do_3d_projection(self)  ◀ GOLD
    calls: Line3DCollection.set_segments  ◀ GOLD
    called by: Axes3D.draw, Axis.draw  ◀ GOLD
  L228 _path_to_3d_segment(path, zs=0, zdir='z')  ◀ GOLD
    calls: juggle_axes  ◀ GOLD
    called by: _paths_to_3d_segments  ◀ GOLD
  L331 Patch3D.set_3d_properties(self, verts, zs=0, zdir='z')  ◀ GOLD
    called by: line_2d_to_3d, patch_collection_2d_to_3d, patch_2d_to_3d  ◀ GOLD
  L526 Path3DCollection.set_3d_properties(self, zs, zdir)  ◀ GOLD
    called by: line_2d_to_3d, Path3DCollection.__init__, patch_collection_2d_to_3d  ◀ GOLD
  L401 Patch3DCollection.__init__(self, *args, zs=0, zdir='z', depthshade=True, **kwargs)  ◀ GOLD
    calls: Patch3DCollection.set_3d_properties  ◀ GOLD
  L744 Poly3DCollection.set_verts(self, verts, closed=True)  ◀ GOLD
    called by: Poly3DCollection.do_3d_projection  ◀ GOLD
  L362 PathPatch3D.do_3d_projection(self)  ◀ GOLD
    called by: Axes3D.draw, Axis.draw  ◀ GOLD
    overrides: Patch3D.do_3d_projection  ◀ GOLD
  L775 Poly3DCollection.do_3d_projection(self)  ◀ GOLD
    calls: Poly3DCollection.set_verts  ◀ GOLD
    called by: Axes3D.draw, Axis.draw  ◀ GOLD
  L636 patch_collection_2d_to_3d(col, zs=0, zdir='z', depthshade=True)  ◀ GOLD
    calls: Line3D.set_3d_properties  ◀ GOLD
    called by: Axes3D.scatter, Axes3D.add_collection3d  ◀ GOLD
  L584 Path3DCollection.do_3d_projection(self)  ◀ GOLD
    called by: Axes3D.draw, Axis.draw  ◀ GOLD
  L238 _paths_to_3d_segments(paths, zs=0, zdir='z')  ◀ GOLD
    calls: _path_to_3d_segment  ◀ GOLD
    called by: line_collection_2d_to_3d, Axes3D._3d_extend_contour  ◀ GOLD
  L563 Path3DCollection.set_linewidth(self, lw)  ◀ GOLD
    called by: RendererPdf.draw_tex, Axis.draw, Axes3D.__init__  ◀ GOLD
  L267 _paths_to_3d_segments_with_codes(paths, zs=0, zdir='z')  ◀ GOLD
    calls: _path_to_3d_segment_with_codes  ◀ GOLD
    called by: poly_collection_2d_to_3d  ◀ GOLD
  L339 Patch3D.do_3d_projection(self)  ◀ GOLD
    called by: Axes3D.draw, Axis.draw  ◀ GOLD
  L292 Line3DCollection.set_segments(self, segments)  ◀ GOLD
    called by: line_collection_2d_to_3d, Line3DCollection.do_3d_projection, Axis.draw  ◀ GOLD
  L558 Path3DCollection.set_sizes(self, sizes, dpi=72.0)  ◀ GOLD
  L379 patch_2d_to_3d(patch, z=0, zdir='z')  ◀ GOLD
    calls: Line3D.set_3d_properties, Patch3D.set_3d_properties  ◀ GOLD
    called by: Axes3D.bar  ◀ GOLD
  L93 Text3D.__init__(self, x=0, y=0, z=0, text='', zdir='z', **kwargs)  ◀ GOLD
    calls: Text3D.set_3d_properties  ◀ GOLD
  L39 get_dir_vector(zdir)  ◀ GOLD
    called by: Axes3D.errorbar, Text3D.set_position_3d, Text3D.set_3d_properties  ◀ GOLD
  L358 PathPatch3D.set_3d_properties(self, path, zs=0, zdir='z')  ◀ GOLD
    calls: Line3D.set_3d_properties, Patch3D.set_3d_properties  ◀ GOLD
    called by: line_2d_to_3d  ◀ GOLD
  L101 Text3D.set_position_3d(self, xyz, zdir=None)  ◀ GOLD
    calls: get_dir_vector  ◀ GOLD
  L153 text_2d_to_3d(obj, z=0, zdir='z')  ◀ GOLD
    calls: Line3D.set_3d_properties, Patch3D.set_3d_properties  ◀ GOLD
    called by: Axes3D.text  ◀ GOLD
  [bridge] L885 juggle_axes(xs, ys, zs, zdir)  ◀ GOLD
    called by: Axes3D.plot, Line3D.set_3d_properties, Axes3D.bar  ◀ GOLD
  [bridge] L129 Text3D.set_3d_properties(self, z=0, zdir='z')  ◀ GOLD
    called by: line_2d_to_3d, patch_collection_2d_to_3d, patch_2d_to_3d  ◀ GOLD
  [bridge] L876 poly_collection_2d_to_3d(col, zs=0, zdir='z')  ◀ GOLD
    calls: Line3D.set_3d_properties, Patch3D.set_3d_properties  ◀ GOLD
    called by: Axes3D.add_collection3d  ◀ GOLD
  [bridge] L442 Patch3DCollection.set_3d_properties(self, zs, zdir)  ◀ GOLD
    called by: line_2d_to_3d, Patch3DCollection.__init__, patch_collection_2d_to_3d  ◀ GOLD
[#2] lib/mpl_toolkits/mplot3d/axes3d.py
  L1249 Axes3D.plot(self, xs, ys, *args, zdir='z', **kwargs)
    calls: line_2d_to_3d
    called by: Axes3D.stem, main
  L1572 Axes3D.plot_wireframe(self, X, Y, Z, **kwargs)
    calls: _AxesBase.has_data, Axes3D.auto_scale_xyz, GraphicsContextPdf.pop
  L2177 Axes3D.bar(self, left, height, zs=0, zdir='z', *args, **kwargs)
    calls: patch_2d_to_3d, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L2103 Axes3D.scatter(self, xs, ys, zs=0, zdir='z', s=20, c=None, depthshade=True, *args, **kwargs)
    calls: patch_collection_2d_to_3d, Axes3D.set_zmargin, _AxesBase.has_data
  L2773 Axes3D.errorbar(self, x, y, z, zerr=None, yerr=None, xerr=None, fmt='', barsabove=False, errorevery=1, ecolor=None, elinewidth=None, capsize=None, capthick=None, xlolims=False, xuplims=False, ylolims=False, yuplims=False, zlolims=False, zuplims=False, **kwargs)
    calls: line_2d_to_3d, Axes3D.quiver, get_dir_vector
  L1882 Axes3D.contour(self, X, Y, Z, *args, extend3d=False, stride=5, zdir='z', offset=None, **kwargs)
    calls: Axes3D.add_contour_set, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L2556 Axes3D.voxels(self, *args, facecolors=None, edgecolors=None, shade=True, lightsource=None, **kwargs)
    calls: Axes3D._generate_normals, Axes3D.add_collection3d, Axes3D.auto_scale_xyz
  L1236 Axes3D.text(self, x, y, z, s, zdir=None, **kwargs)
    calls: text_2d_to_3d
  L997 Axes3D.format_coord(self, xd, yd)
  L1493 Axes3D._generate_normals(self, polygons)
    called by: Axes3D.voxels, Axes3D._3d_extend_contour, Axes3D.bar3d
  L1922 Axes3D.tricontour(self, *args, extend3d=False, stride=5, zdir='z', offset=None, **kwargs)
    calls: Axes3D.add_contour_set, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L2404 Axes3D.quiver(self, *args, length=1, arrow_length_ratio=0.3, pivot='tail', normalize=False, **kwargs)
    calls: _AxesBase.has_data, Axes3D.auto_scale_xyz
    called by: Axes3D.errorbar
  L2067 Axes3D.add_collection3d(self, col, zs=0, zdir='z')
    calls: line_collection_2d_to_3d
    called by: Axes3D.voxels, Axes3D._3d_extend_contour
  L1791 Axes3D._3d_extend_contour(self, cset, stride=5)
    calls: Axes3D._generate_normals, Axes3D.add_collection3d, _paths_to_3d_segments
  L3113 Axes3D.stem(self, x, y, z, *, linefmt='C0-', markerfmt='C0o', basefmt='C3-', bottom=0, label=None, orientation='z')
    calls: Axes3D.plot, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L891 Axes3D.mouse_init(self, rotate_btn=1, zoom_btn=3)
    called by: Axes3D.__init__
  L2231 Axes3D.bar3d(self, x, y, z, dx, dy, dz, color=None, zsort='average', shade=True, lightsource=None, *args, **kwargs)
    calls: Axes3D._generate_normals, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L1985 Axes3D.contourf(self, X, Y, Z, *args, zdir='z', offset=None, **kwargs)
    calls: _AxesBase.has_data, _preprocess_data
  L1690 Axes3D.plot_trisurf(self, *args, color=None, norm=None, vmin=None, vmax=None, lightsource=None, **kwargs)
    calls: ScalarMappable.to_rgba, Axes3D._generate_normals, _AxesBase.has_data
  L408 Axes3D.draw(self, renderer)
    calls: Line3DCollection.do_3d_projection, PathPatch3D.do_3d_projection, Poly3DCollection.do_3d_projection
  L2019 Axes3D.tricontourf(self, *args, zdir='z', offset=None, **kwargs)
    calls: _AxesBase.has_data, _preprocess_data, GraphicsContextPdf.pop
  L477 Axes3D.set_zmargin(self, m)
    called by: Axes3D.scatter
  L1842 Axes3D.add_contour_set(self, cset, extend3d=False, stride=5, zdir='z', offset=None)
    calls: line_collection_2d_to_3d
    called by: Axes3D.contour, Axes3D.tricontour
  L55 Axes3D.__init__(self, fig, rect=None, *args, elev=30, azim=-60, roll=0, sharez=None, proj_type='persp', box_aspect=None, computed_zorder=True, focal_length=None, **kwargs)
    calls: Axes3D.mouse_init, Path3DCollection.set_linewidth, GraphicsContextPdf.pop
  L214 Axes3D._init_axis(self)
  [bridge] L570 Axes3D.auto_scale_xyz(self, X, Y, Z=None, had_data=None)
    called by: Axes3D.plot, Axes3D.plot_wireframe, Axes3D.bar
[#3] lib/matplotlib/artist.py
  L1708 setp(obj, *args, file=None, **kwargs)
  L67 _finalize_rasterization(draw)
[#4] lib/matplotlib/cm.py
  L396 ScalarMappable.to_rgba(self, x, alpha=None, bytes=False, norm=True)
    called by: Axes3D.plot_trisurf
[#5] lib/mpl_toolkits/mplot3d/axis3d.py
  L142 Axis._init3d(self)
  L261 Axis._get_tickdir(self)
    called by: Axis.draw
  L281 Axis.draw_pane(self, renderer)
    called by: Axes3D.draw
  L299 Axis.draw(self, renderer)
    calls: Line3DCollection.do_3d_projection, PathPatch3D.do_3d_projection, Axis._get_tickdir
[#6] lib/matplotlib/backends/backend_agg.py
  L250 RendererAgg.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
[#7] lib/matplotlib/image.py
  L1264 PcolorImage.set_data(self, x, y, A)
  L1113 NonUniformImage.set_data(self, x, y, A)
[#8] lib/matplotlib/ticker.py
  L1041 LogFormatter._pprint_val(self, x, d)
[#9] examples/user_interfaces/mpl_with_glade3_sgskip.py
  L23 main()
    calls: Axes3D.plot, Axes.plot
[#10] lib/matplotlib/cbook/__init__.py
  L1847 _array_perimeter(arr)
[#11] lib/matplotlib/legend_handler.py
  L255 _Line2DHandleList.__getitem__(self, index)
[#12] lib/matplotlib/__init__.py
  L769 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
  [bridge] L1348 _preprocess_data(func=None, *, replace_names=None, label_namer=None)
    called by: Axes3D.bar, Axes3D.scatter, Axes3D.errorbar
[#13] lib/matplotlib/backends/backend_pdf.py
  L2257 RendererPdf.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
    calls: Path3DCollection.set_linewidth
  L2467 GraphicsContextPdf.stroke(self)
    called by: FigureCanvasGTK3._post_draw
  L1609 PdfFile.addGouraudTriangles(self, points, colors)
  L2436 RendererPdf._draw_xobject_glyph(self, font, fontsize, glyph_idx, x, y)
  [bridge] L2558 GraphicsContextPdf.pop(self)
    called by: Axes3D.plot, Axes3D.plot_wireframe, Axes3D.errorbar
[#14] lib/matplotlib/backends/backend_ps.py
  L579 RendererPS.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
  L440 RendererPS.draw_image(self, gc, x, y, im, transform=None)
[#15] lib/matplotlib/backend_bases.py
  L456 RendererBase.draw_image(self, gc, x, y, im, transform=None)
  L1665 FigureCanvasBase._fix_ipython_backend2gui(cls)
  L306 RendererBase.draw_gouraud_triangles(self, gc, triangles_array, colors_array, transform)
  L3521 _Backend.show(cls, *, block=None)
  L510 RendererBase.draw_text(self, gc, x, y, s, prop, angle, ismath=False, mtext=None)
[#16] lib/matplotlib/axes/_axes.py
  L1415 Axes.plot(self, *args, scalex=True, scaley=True, data=None, **kwargs)
    called by: Axes3D.plot, main
  L186 Axes.legend(self, *args, **kwargs)
    called by: Game.draw
[#17] lib/matplotlib/backends/backend_tkcairo.py
  L11 FigureCanvasTkCairo.draw(self)
[#18] lib/matplotlib/_afm.py
  L186 _parse_char_metrics(fh)
[#19] lib/matplotlib/backends/backend_qt.py
  L459 FigureCanvasQT.drawRectangle(self, rect)
[#20] lib/matplotlib/backends/backend_gtk3.py
  L248 FigureCanvasGTK3._post_draw(self, widget, ctx)
    calls: GraphicsContextPdf.stroke
  L278 FigureCanvasGTK3.on_draw_event(self, widget, ctx)
[#21] lib/matplotlib/collections.py
  L1372 LineCollection.__init__(self, segments, *, zorder=2, **kwargs)
[#22] examples/mplot3d/pathpatch3d.py
  L17 text3d(ax, xyz, s, zdir='z', size=None, angle=0, usetex=False, **kwargs)
[#23] examples/event_handling/pong_sgskip.py
  L193 Game.draw(self)
    calls: Axes.legend, FigureBase.legend
[#24] lib/matplotlib/lines.py
  L258 Line2D.__str__(self)
[#25] lib/matplotlib/backends/backend_wx.py
  L605 _FigureCanvasWxBase.gui_repaint(self, drawDC=None)
[#26] lib/matplotlib/tri/triinterpolate.py
  L792 _ReducedHCT_Element.get_d2Sidksij2(self, alpha, ecc)
[#27] lib/matplotlib/figure.py
  L994 FigureBase.legend(self, *args, **kwargs)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
    called by: Game.draw
[#28] lib/mpl_toolkits/mplot3d/proj3d.py
  L75 view_transformation(E, R, V, roll)
[#29] lib/matplotlib/axes/_base.py
  [bridge] L2170 _AxesBase.has_data(self)
    called by: Axes3D.plot, Axes3D.plot_wireframe, Axes3D.bar
  [bridge] L2235 _AxesBase.add_collection(self, collection, autolim=True)
    called by: Axes3D.plot_wireframe, Axes3D.errorbar, Axes3D.quiver
[#30] lib/matplotlib/blocking_input.py
  [bridge] L234 BlockingMouseInput.pop(self, event, index=-1)
    called by: Axes3D.plot, Axes3D.plot_wireframe, Axes3D.errorbar
```

## Pure 10k model response

```text
REASONING: The error occurs because the `Line3D` object does not have the `_verts3d` attribute after plotting. This suggests that the `Line3D` objects are not being properly initialized or updated with their 3D coordinates. The `Line3D` objects are created using the `line_2d_to_3d` function, which sets the 3D properties of the line. However, the `Line3D` objects are not being updated with their 3D coordinates after plotting. This could be due to a bug in the `line_2d_to_3d` function or a problem with how the `Line3D` objects are being used.
FILES:
lib/mpl_toolkits/mplot3d/art3d.py
lib/mpl_toolkits/mplot3d/axes3d.py
lib/matplotlib/artist.py
lib/matplotlib/cm.py
lib/mpl_toolkits/mplot3d/axis3d.py
lib/matplotlib/backends/backend_agg.py
lib/matplotlib/image.py
lib/matplotlib/ticker.py
lib/matplotlib/examples/user_interfaces/mpl_with_glade3_sgskip.py
lib/matplotlib/cbook/__init__.py
lib/matplotlib/legend_handler.py
lib/matplotlib/__init__.py
lib/matplotlib/backends/backend_pdf.py
lib/matplotlib/backends/backend_ps.py
lib/matplotlib/backends/backend_bases.py
lib/matplotlib/axes/_axes.py
lib/matplotlib/backends/backend_tkcairo.py
lib/matplotlib/_afm.py
lib/matplotlib/backends/backend_qt.py
lib/matplotlib/backends/backend_gtk3.py
lib/matplotlib/collections.py
lib/matplotlib/examples/mplot3d/pathpatch3d.py
lib/matplotlib/event_handling/pong_sgskip.py
lib/matplotlib/lines.py
lib/matplotlib/backends/backend_wx.py
lib/matplotlib/tri/triinterpolate.py
lib/matplotlib/figure.py
lib/mpl_toolkits/mplot3d/proj3d.py
lib/matplotlib/axes/_base.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
[Bug]: 'Line3D' object has no attribute '_verts3d'
### Bug summary

I use matplotlib 3D to visualize some lines in 3D. When I first run the following code, the code can run right. But, if I give `x_s_0[n]` a numpy array, it will report the error 'input operand has more dimensions than allowed by the axis remapping'. The point is when next I give  `x_s_0[n]` and other variables an int number, the AttributeError: 'Line3D' object has no attribute '_verts3d' will appear and can not be fixed whatever I change the variables or delete them. The error can be only fixed when I restart the kernel of ipython console. I don't know why it happens, so I come here for help.

### Code for reproduction

```python
x_s_0 = np.array(['my int number list'])
x_e_0 = np.array(['my int number list'])
y_s_0 = np.array(['my int number list'])
y_e_0 = np.array(['my int number list'])
z_s_0 = np.array(['my int number list'])
z_e_0 = np.array(['my int number list'])

fig = plt.figure()
        ax = fig.gca(projection='3d')
        ax.view_init(elev=90, azim=0)
        ax.set_zlim3d(-10, 10)
        clr_list = 'r-'

        for n in range(np.size(z_s_0, axis=0)):
            ax.plot([int(x_s_0[n]), int(x_e_0[n])],
                    [int(y_s_0[n]), int(y_e_0[n])],
                    [int(z_s_0[n]), int(z_e_0[n])], clr_list)

        plt.xlabel('x')
        plt.ylabel('y')
        # ax.zlabel('z')
        plt.title('90-0')
        plt.show()
```


### Actual outcome

Traceback (most recent call last):
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/IPython/core/interactiveshell.py", line 3444, in run_code
    exec(code_obj, self.user_global_ns, self.user_ns)
  File "<ipython-input-80-e04907066a16>", line 20, in <module>
    plt.show()
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/pyplot.py", line 368, in show
    return _backend_mod.show(*args, **kwargs)
  File "/home/hanyaning/.pycharm_helpers/pycharm_matplotlib_backend/backend_interagg.py", line 29, in __call__
    manager.show(**kwargs)
  File "/home/hanyaning/.pycharm_helpers/pycharm_matplotlib_backend/backend_interagg.py", line 112, in show
    self.canvas.show()
  File "/home/hanyaning/.pycharm_helpers/pycharm_matplotlib_backend/backend_interagg.py", line 68, in show
    FigureCanvasAgg.draw(self)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/backends/backend_agg.py", line 436, in draw
    self.figure.draw(self.renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 73, in draw_wrapper
    result = draw(artist, renderer, *args, **kwargs)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 50, in draw_wrapper
    return draw(artist, renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/figure.py", line 2803, in draw
    mimage._draw_list_compositing_images(
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/image.py", line 132, in _draw_list_compositing_images
    a.draw(renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 50, in draw_wrapper
    return draw(artist, renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/mpl_toolkits/mplot3d/axes3d.py", line 469, in draw
    super().draw(renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 50, in draw_wrapper
    return draw(artist, renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/axes/_base.py", line 3082, in draw
    mimage._draw_list_compositing_images(
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/image.py", line 132, in _draw_list_compositing_images
    a.draw(renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/matplotlib/artist.py", line 50, in draw_wrapper
    return draw(artist, renderer)
  File "/home/hanyaning/anaconda3/envs/SBeA/lib/python3.8/site-packages/mpl_toolkits/mplot3d/art3d.py", line 215, in draw
    xs3d, ys3d, zs3d = self._verts3d
AttributeError: 'Line3D' object has no attribute '_verts3d'

### Expected outcome

Some 3D lines

### Additional information

_No response_

### Operating system

Local: windows + pycharm, Remote: Ubuntu 20.04

### Matplotlib Version

3.5.0

### Matplotlib Backend

module://backend_interagg

### Python version

3.8.12

### Jupyter version

_No response_

### Installation

pip

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
lib/mpl_toolkits/mplot3d/art3d.py
  L213 Line3D.draw(self, renderer)
  L178 Line3D.set_data_3d(self, *args)
  L164 Line3D.__init__(self, xs, ys, zs, *args, **kwargs)
  L684 Poly3DCollection.__init__(self, verts, *args, zsort='average', **kwargs)
  L171 Line3D.set_3d_properties(self, zs=0, zdir='z')
    called by: line_2d_to_3d, patch_collection_2d_to_3d, patch_2d_to_3d
  L221 line_2d_to_3d(line, zs=0, zdir='z')
    calls: Line3D.set_3d_properties
    called by: Axes3D.plot, Axes3D.errorbar
  L201 Line3D.get_data_3d(self)
  L496 Path3DCollection.__init__(self, *args, zs=0, zdir='z', depthshade=True, **kwargs)
    calls: Path3DCollection.set_3d_properties
  L135 Text3D.draw(self, renderer)
  L517 Path3DCollection.draw(self, renderer)
  L252 _path_to_3d_segment_with_codes(path, zs=0, zdir='z')
    calls: juggle_axes
    called by: _paths_to_3d_segments_with_codes
  L315 line_collection_2d_to_3d(col, zs=0, zdir='z')
    calls: _paths_to_3d_segments, Line3DCollection.set_segments
    called by: Axes3D.add_collection3d
  L299 Line3DCollection.do_3d_projection(self)
    calls: Line3DCollection.set_segments
    called by: Axes3D.draw, Axis.draw
  L228 _path_to_3d_segment(path, zs=0, zdir='z')
    calls: juggle_axes
    called by: _paths_to_3d_segments
  L331 Patch3D.set_3d_properties(self, verts, zs=0, zdir='z')
    called by: line_2d_to_3d, patch_collection_2d_to_3d, patch_2d_to_3d
  L526 Path3DCollection.set_3d_properties(self, zs, zdir)
    called by: line_2d_to_3d, Path3DCollection.__init__, patch_collection_2d_to_3d
  L401 Patch3DCollection.__init__(self, *args, zs=0, zdir='z', depthshade=True, **kwargs)
    calls: Patch3DCollection.set_3d_properties
  L744 Poly3DCollection.set_verts(self, verts, closed=True)
    called by: Poly3DCollection.do_3d_projection
  L362 PathPatch3D.do_3d_projection(self)
    called by: Axes3D.draw, Axis.draw
    overrides: Patch3D.do_3d_projection
  L775 Poly3DCollection.do_3d_projection(self)
    calls: Poly3DCollection.set_verts
    called by: Axes3D.draw, Axis.draw
  L636 patch_collection_2d_to_3d(col, zs=0, zdir='z', depthshade=True)
    calls: Line3D.set_3d_properties
    called by: Axes3D.scatter, Axes3D.add_collection3d
  L584 Path3DCollection.do_3d_projection(self)
    called by: Axes3D.draw, Axis.draw
  L238 _paths_to_3d_segments(paths, zs=0, zdir='z')
    calls: _path_to_3d_segment
    called by: line_collection_2d_to_3d, Axes3D._3d_extend_contour
  L563 Path3DCollection.set_linewidth(self, lw)
    called by: RendererPdf.draw_tex, Axis.draw, Axes3D.__init__
  L267 _paths_to_3d_segments_with_codes(paths, zs=0, zdir='z')
    calls: _path_to_3d_segment_with_codes
    called by: poly_collection_2d_to_3d
  L339 Patch3D.do_3d_projection(self)
    called by: Axes3D.draw, Axis.draw
  L292 Line3DCollection.set_segments(self, segments)
    called by: line_collection_2d_to_3d, Line3DCollection.do_3d_projection, Axis.draw
  L558 Path3DCollection.set_sizes(self, sizes, dpi=72.0)
  L379 patch_2d_to_3d(patch, z=0, zdir='z')
    calls: Line3D.set_3d_properties, Patch3D.set_3d_properties
    called by: Axes3D.bar
  L93 Text3D.__init__(self, x=0, y=0, z=0, text='', zdir='z', **kwargs)
    calls: Text3D.set_3d_properties
  L39 get_dir_vector(zdir)
    called by: Axes3D.errorbar, Text3D.set_position_3d, Text3D.set_3d_properties
  L358 PathPatch3D.set_3d_properties(self, path, zs=0, zdir='z')
    calls: Line3D.set_3d_properties, Patch3D.set_3d_properties
    called by: line_2d_to_3d
  L101 Text3D.set_position_3d(self, xyz, zdir=None)
    calls: get_dir_vector
  L153 text_2d_to_3d(obj, z=0, zdir='z')
    calls: Line3D.set_3d_properties, Patch3D.set_3d_properties
    called by: Axes3D.text
  [bridge] L885 juggle_axes(xs, ys, zs, zdir)
    called by: Axes3D.plot, Line3D.set_3d_properties, Axes3D.bar
  [bridge] L129 Text3D.set_3d_properties(self, z=0, zdir='z')
    called by: line_2d_to_3d, patch_collection_2d_to_3d, patch_2d_to_3d
  [bridge] L876 poly_collection_2d_to_3d(col, zs=0, zdir='z')
    calls: Line3D.set_3d_properties, Patch3D.set_3d_properties
    called by: Axes3D.add_collection3d
  [bridge] L442 Patch3DCollection.set_3d_properties(self, zs, zdir)
    called by: line_2d_to_3d, Patch3DCollection.__init__, patch_collection_2d_to_3d
lib/mpl_toolkits/mplot3d/axes3d.py
  L1249 Axes3D.plot(self, xs, ys, *args, zdir='z', **kwargs)
    calls: line_2d_to_3d
    called by: Axes3D.stem, main
  L1572 Axes3D.plot_wireframe(self, X, Y, Z, **kwargs)
    calls: _AxesBase.has_data, Axes3D.auto_scale_xyz, GraphicsContextPdf.pop
  L2177 Axes3D.bar(self, left, height, zs=0, zdir='z', *args, **kwargs)
    calls: patch_2d_to_3d, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L2103 Axes3D.scatter(self, xs, ys, zs=0, zdir='z', s=20, c=None, depthshade=True, *args, **kwargs)
    calls: patch_collection_2d_to_3d, Axes3D.set_zmargin, _AxesBase.has_data
  L2773 Axes3D.errorbar(self, x, y, z, zerr=None, yerr=None, xerr=None, fmt='', barsabove=False, errorevery=1, ecolor=None, elinewidth=None, capsize=None, capthick=None, xlolims=False, xuplims=False, ylolims=False, yuplims=False, zlolims=False, zuplims=False, **kwargs)
    calls: line_2d_to_3d, Axes3D.quiver, get_dir_vector
  L1882 Axes3D.contour(self, X, Y, Z, *args, extend3d=False, stride=5, zdir='z', offset=None, **kwargs)
    calls: Axes3D.add_contour_set, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L2556 Axes3D.voxels(self, *args, facecolors=None, edgecolors=None, shade=True, lightsource=None, **kwargs)
    calls: Axes3D._generate_normals, Axes3D.add_collection3d, Axes3D.auto_scale_xyz
  L1236 Axes3D.text(self, x, y, z, s, zdir=None, **kwargs)
    calls: text_2d_to_3d
  L997 Axes3D.format_coord(self, xd, yd)
  L1493 Axes3D._generate_normals(self, polygons)
    called by: Axes3D.voxels, Axes3D._3d_extend_contour, Axes3D.bar3d
  L1922 Axes3D.tricontour(self, *args, extend3d=False, stride=5, zdir='z', offset=None, **kwargs)
    calls: Axes3D.add_contour_set, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L2404 Axes3D.quiver(self, *args, length=1, arrow_length_ratio=0.3, pivot='tail', normalize=False, **kwargs)
    calls: _AxesBase.has_data, Axes3D.auto_scale_xyz
    called by: Axes3D.errorbar
  L2067 Axes3D.add_collection3d(self, col, zs=0, zdir='z')
    calls: line_collection_2d_to_3d
    called by: Axes3D.voxels, Axes3D._3d_extend_contour
  L1791 Axes3D._3d_extend_contour(self, cset, stride=5)
    calls: Axes3D._generate_normals, Axes3D.add_collection3d, _paths_to_3d_segments
  L3113 Axes3D.stem(self, x, y, z, *, linefmt='C0-', markerfmt='C0o', basefmt='C3-', bottom=0, label=None, orientation='z')
    calls: Axes3D.plot, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L891 Axes3D.mouse_init(self, rotate_btn=1, zoom_btn=3)
    called by: Axes3D.__init__
  L2231 Axes3D.bar3d(self, x, y, z, dx, dy, dz, color=None, zsort='average', shade=True, lightsource=None, *args, **kwargs)
    calls: Axes3D._generate_normals, _AxesBase.has_data, Axes3D.auto_scale_xyz
  L1985 Axes3D.contourf(self, X, Y, Z, *args, zdir='z', offset=None, **kwargs)
    calls: _AxesBase.has_data, _preprocess_data
  L1690 Axes3D.plot_trisurf(self, *args, color=None, norm=None, vmin=None, vmax=None, lightsource=None, **kwargs)
    calls: ScalarMappable.to_rgba, Axes3D._generate_normals, _AxesBase.has_data
  L408 Axes3D.draw(self, renderer)
    calls: Line3DCollection.do_3d_projection, PathPatch3D.do_3d_projection, Poly3DCollection.do_3d_projection
  L2019 Axes3D.tricontourf(self, *args, zdir='z', offset=None, **kwargs)
    calls: _AxesBase.has_data, _preprocess_data, GraphicsContextPdf.pop
  L477 Axes3D.set_zmargin(self, m)
    called by: Axes3D.scatter
  L1842 Axes3D.add_contour_set(self, cset, extend3d=False, stride=5, zdir='z', offset=None)
    calls: line_collection_2d_to_3d
    called by: Axes3D.contour, Axes3D.tricontour
  L55 Axes3D.__init__(self, fig, rect=None, *args, elev=30, azim=-60, roll=0, sharez=None, proj_type='persp', box_aspect=None, computed_zorder=True, focal_length=None, **kwargs)
    calls: Axes3D.mouse_init, Path3DCollection.set_linewidth, GraphicsContextPdf.pop
  L214 Axes3D._init_axis(self)
  [bridge] L570 Axes3D.auto_scale_xyz(self, X, Y, Z=None, had_data=None)
    called by: Axes3D.plot, Axes3D.plot_wireframe, Axes3D.bar
lib/matplotlib/artist.py
  L1708 setp(obj, *args, file=None, **kwargs)
  L67 _finalize_rasterization(draw)
lib/matplotlib/cm.py
  L396 ScalarMappable.to_rgba(self, x, alpha=None, bytes=False, norm=True)
    called by: Axes3D.plot_trisurf
lib/mpl_toolkits/mplot3d/axis3d.py
  L142 Axis._init3d(self)
  L261 Axis._get_tickdir(self)
    called by: Axis.draw
  L281 Axis.draw_pane(self, renderer)
    called by: Axes3D.draw
  L299 Axis.draw(self, renderer)
    calls: Line3DCollection.do_3d_projection, PathPatch3D.do_3d_projection, Axis._get_tickdir
lib/matplotlib/backends/backend_agg.py
  L250 RendererAgg.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
lib/matplotlib/image.py
  L1264 PcolorImage.set_data(self, x, y, A)
  L1113 NonUniformImage.set_data(self, x, y, A)
lib/matplotlib/ticker.py
  L1041 LogFormatter._pprint_val(self, x, d)
examples/user_interfaces/mpl_with_glade3_sgskip.py
  L23 main()
    calls: Axes3D.plot, Axes.plot
lib/matplotlib/cbook/__init__.py
  L1847 _array_perimeter(arr)
lib/matplotlib/legend_handler.py
  L255 _Line2DHandleList.__getitem__(self, index)
lib/matplotlib/__init__.py
  L769 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
  [bridge] L1348 _preprocess_data(func=None, *, replace_names=None, label_namer=None)
    called by: Axes3D.bar, Axes3D.scatter, Axes3D.errorbar
lib/matplotlib/backends/backend_pdf.py
  L2257 RendererPdf.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
    calls: Path3DCollection.set_linewidth
  L2467 GraphicsContextPdf.stroke(self)
    called by: FigureCanvasGTK3._post_draw
  L1609 PdfFile.addGouraudTriangles(self, points, colors)
  L2436 RendererPdf._draw_xobject_glyph(self, font, fontsize, glyph_idx, x, y)
  [bridge] L2558 GraphicsContextPdf.pop(self)
    called by: Axes3D.plot, Axes3D.plot_wireframe, Axes3D.errorbar
lib/matplotlib/backends/backend_ps.py
  L579 RendererPS.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
  L440 RendererPS.draw_image(self, gc, x, y, im, transform=None)
lib/matplotlib/backend_bases.py
  L456 RendererBase.draw_image(self, gc, x, y, im, transform=None)
  L1665 FigureCanvasBase._fix_ipython_backend2gui(cls)
  L306 RendererBase.draw_gouraud_triangles(self, gc, triangles_array, colors_array, transform)
  L3521 _Backend.show(cls, *, block=None)
  L510 RendererBase.draw_text(self, gc, x, y, s, prop, angle, ismath=False, mtext=None)
lib/matplotlib/axes/_axes.py
  L1415 Axes.plot(self, *args, scalex=True, scaley=True, data=None, **kwargs)
    called by: Axes3D.plot, main
  L186 Axes.legend(self, *args, **kwargs)
    called by: Game.draw
lib/matplotlib/backends/backend_tkcairo.py
  L11 FigureCanvasTkCairo.draw(self)
lib/matplotlib/_afm.py
  L186 _parse_char_metrics(fh)
lib/matplotlib/backends/backend_qt.py
  L459 FigureCanvasQT.drawRectangle(self, rect)
lib/matplotlib/backends/backend_gtk3.py
  L248 FigureCanvasGTK3._post_draw(self, widget, ctx)
    calls: GraphicsContextPdf.stroke
  L278 FigureCanvasGTK3.on_draw_event(self, widget, ctx)
lib/matplotlib/collections.py
  L1372 LineCollection.__init__(self, segments, *, zorder=2, **kwargs)
examples/mplot3d/pathpatch3d.py
  L17 text3d(ax, xyz, s, zdir='z', size=None, angle=0, usetex=False, **kwargs)
examples/event_handling/pong_sgskip.py
  L193 Game.draw(self)
    calls: Axes.legend, FigureBase.legend
lib/matplotlib/lines.py
  L258 Line2D.__str__(self)
lib/matplotlib/backends/backend_wx.py
  L605 _FigureCanvasWxBase.gui_repaint(self, drawDC=None)
lib/matplotlib/tri/triinterpolate.py
  L792 _ReducedHCT_Element.get_d2Sidksij2(self, alpha, ecc)
lib/matplotlib/figure.py
  L994 FigureBase.legend(self, *args, **kwargs)
    calls: GraphicsContextPdf.pop, BlockingMouseInput.pop
    called by: Game.draw
lib/mpl_toolkits/mplot3d/proj3d.py
  L75 view_transformation(E, R, V, roll)
lib/matplotlib/axes/_base.py
  [bridge] L2170 _AxesBase.has_data(self)
    called by: Axes3D.plot, Axes3D.plot_wireframe, Axes3D.bar
  [bridge] L2235 _AxesBase.add_collection(self, collection, autolim=True)
    called by: Axes3D.plot_wireframe, Axes3D.errorbar, Axes3D.quiver
lib/matplotlib/blocking_input.py
  [bridge] L234 BlockingMouseInput.pop(self, event, index=-1)
    called by: Axes3D.plot, Axes3D.plot_wireframe, Axes3D.errorbar
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
