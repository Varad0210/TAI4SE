# matplotlib__matplotlib-23563 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `lib/mpl_toolkits/mplot3d/art3d.py` |
| Gold in BM25 view | ✅ #1 of 28 files |
| View tokens | 2454 |
| SWE-agent hit@1 (`path_compatible`) | 2/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `lib/mpl_toolkits/mplot3d/axes3d.py`, `lib/mpl_toolkits/mplot3d/artist.py`, `lib/matplotlib/artist.py` (+6) |
| SWE-agent `none` | ❌ | submitted | 9 | `lib/mpl_toolkits/mplot3d/axes3d.py` |
| SWE-agent `mask` | ✅ | submitted | 10 | `lib/mpl_toolkits/mplot3d/art3d.py` |
| SWE-agent `custom` | ✅ | submitted | 8 | `lib/mpl_toolkits/mplot3d/art3d.py` |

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

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] lib/mpl_toolkits/mplot3d/art3d.py  ◀ GOLD
  L213 Line3D.draw(self, renderer)  ◀ GOLD
  L178 Line3D.set_data_3d(self, *args)  ◀ GOLD
  L164 Line3D.__init__(self, xs, ys, zs, *args, **kwargs)  ◀ GOLD
  L684 Poly3DCollection.__init__(self, verts, *args, zsort='average', **kwargs)  ◀ GOLD
  L171 Line3D.set_3d_properties(self, zs=0, zdir='z')  ◀ GOLD
  L221 line_2d_to_3d(line, zs=0, zdir='z')  ◀ GOLD
  L201 Line3D.get_data_3d(self)  ◀ GOLD
  L496 Path3DCollection.__init__(self, *args, zs=0, zdir='z', depthshade=True, **kwargs)  ◀ GOLD
  L135 Text3D.draw(self, renderer)  ◀ GOLD
  L517 Path3DCollection.draw(self, renderer)  ◀ GOLD
  L252 _path_to_3d_segment_with_codes(path, zs=0, zdir='z')  ◀ GOLD
  L315 line_collection_2d_to_3d(col, zs=0, zdir='z')  ◀ GOLD
  L299 Line3DCollection.do_3d_projection(self)  ◀ GOLD
  L228 _path_to_3d_segment(path, zs=0, zdir='z')  ◀ GOLD
  L331 Patch3D.set_3d_properties(self, verts, zs=0, zdir='z')  ◀ GOLD
  L526 Path3DCollection.set_3d_properties(self, zs, zdir)  ◀ GOLD
  L401 Patch3DCollection.__init__(self, *args, zs=0, zdir='z', depthshade=True, **kwargs)  ◀ GOLD
  L744 Poly3DCollection.set_verts(self, verts, closed=True)  ◀ GOLD
  L362 PathPatch3D.do_3d_projection(self)  ◀ GOLD
  L775 Poly3DCollection.do_3d_projection(self)  ◀ GOLD
  L636 patch_collection_2d_to_3d(col, zs=0, zdir='z', depthshade=True)  ◀ GOLD
  L584 Path3DCollection.do_3d_projection(self)  ◀ GOLD
  L238 _paths_to_3d_segments(paths, zs=0, zdir='z')  ◀ GOLD
  L563 Path3DCollection.set_linewidth(self, lw)  ◀ GOLD
  L267 _paths_to_3d_segments_with_codes(paths, zs=0, zdir='z')  ◀ GOLD
  L339 Patch3D.do_3d_projection(self)  ◀ GOLD
  L292 Line3DCollection.set_segments(self, segments)  ◀ GOLD
  L558 Path3DCollection.set_sizes(self, sizes, dpi=72.0)  ◀ GOLD
  L379 patch_2d_to_3d(patch, z=0, zdir='z')  ◀ GOLD
  L93 Text3D.__init__(self, x=0, y=0, z=0, text='', zdir='z', **kwargs)  ◀ GOLD
  L39 get_dir_vector(zdir)  ◀ GOLD
  L358 PathPatch3D.set_3d_properties(self, path, zs=0, zdir='z')  ◀ GOLD
  L101 Text3D.set_position_3d(self, xyz, zdir=None)  ◀ GOLD
  L153 text_2d_to_3d(obj, z=0, zdir='z')  ◀ GOLD
[#2] lib/mpl_toolkits/mplot3d/axes3d.py
  L1249 Axes3D.plot(self, xs, ys, *args, zdir='z', **kwargs)
  L1572 Axes3D.plot_wireframe(self, X, Y, Z, **kwargs)
  L2177 Axes3D.bar(self, left, height, zs=0, zdir='z', *args, **kwargs)
  L2103 Axes3D.scatter(self, xs, ys, zs=0, zdir='z', s=20, c=None, depthshade=True, *args, **kwargs)
  L2773 Axes3D.errorbar(self, x, y, z, zerr=None, yerr=None, xerr=None, fmt='', barsabove=False, errorevery=1, ecolor=None, elinewidth=None, capsize=None, capthick=None, xlolims=False, xuplims=False, ylolims=False, yuplims=False, zlolims=False, zuplims=False, **kwargs)
  L1882 Axes3D.contour(self, X, Y, Z, *args, extend3d=False, stride=5, zdir='z', offset=None, **kwargs)
  L2556 Axes3D.voxels(self, *args, facecolors=None, edgecolors=None, shade=True, lightsource=None, **kwargs)
  L1236 Axes3D.text(self, x, y, z, s, zdir=None, **kwargs)
  L997 Axes3D.format_coord(self, xd, yd)
  L1493 Axes3D._generate_normals(self, polygons)
  L1922 Axes3D.tricontour(self, *args, extend3d=False, stride=5, zdir='z', offset=None, **kwargs)
  L2404 Axes3D.quiver(self, *args, length=1, arrow_length_ratio=0.3, pivot='tail', normalize=False, **kwargs)
  L2067 Axes3D.add_collection3d(self, col, zs=0, zdir='z')
  L1791 Axes3D._3d_extend_contour(self, cset, stride=5)
  L3113 Axes3D.stem(self, x, y, z, *, linefmt='C0-', markerfmt='C0o', basefmt='C3-', bottom=0, label=None, orientation='z')
  L891 Axes3D.mouse_init(self, rotate_btn=1, zoom_btn=3)
  L2231 Axes3D.bar3d(self, x, y, z, dx, dy, dz, color=None, zsort='average', shade=True, lightsource=None, *args, **kwargs)
  L1985 Axes3D.contourf(self, X, Y, Z, *args, zdir='z', offset=None, **kwargs)
  L1690 Axes3D.plot_trisurf(self, *args, color=None, norm=None, vmin=None, vmax=None, lightsource=None, **kwargs)
  L408 Axes3D.draw(self, renderer)
  L2019 Axes3D.tricontourf(self, *args, zdir='z', offset=None, **kwargs)
  L477 Axes3D.set_zmargin(self, m)
  L1842 Axes3D.add_contour_set(self, cset, extend3d=False, stride=5, zdir='z', offset=None)
  L55 Axes3D.__init__(self, fig, rect=None, *args, elev=30, azim=-60, roll=0, sharez=None, proj_type='persp', box_aspect=None, computed_zorder=True, focal_length=None, **kwargs)
  L214 Axes3D._init_axis(self)
[#3] lib/matplotlib/artist.py
  L1708 setp(obj, *args, file=None, **kwargs)
  L67 _finalize_rasterization(draw)
[#4] lib/matplotlib/cm.py
  L396 ScalarMappable.to_rgba(self, x, alpha=None, bytes=False, norm=True)
[#5] lib/mpl_toolkits/mplot3d/axis3d.py
  L142 Axis._init3d(self)
  L261 Axis._get_tickdir(self)
  L281 Axis.draw_pane(self, renderer)
  L299 Axis.draw(self, renderer)
[#6] lib/matplotlib/backends/backend_agg.py
  L250 RendererAgg.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
[#7] lib/matplotlib/image.py
  L1264 PcolorImage.set_data(self, x, y, A)
  L1113 NonUniformImage.set_data(self, x, y, A)
[#8] lib/matplotlib/ticker.py
  L1041 LogFormatter._pprint_val(self, x, d)
[#9] examples/user_interfaces/mpl_with_glade3_sgskip.py
  L23 main()
[#10] lib/matplotlib/cbook/__init__.py
  L1847 _array_perimeter(arr)
[#11] lib/matplotlib/legend_handler.py
  L255 _Line2DHandleList.__getitem__(self, index)
[#12] lib/matplotlib/__init__.py
  L769 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
[#13] lib/matplotlib/backends/backend_pdf.py
  L2257 RendererPdf.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
  L2467 GraphicsContextPdf.stroke(self)
  L1609 PdfFile.addGouraudTriangles(self, points, colors)
  L2436 RendererPdf._draw_xobject_glyph(self, font, fontsize, glyph_idx, x, y)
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
  L186 Axes.legend(self, *args, **kwargs)
[#17] lib/matplotlib/backends/backend_tkcairo.py
  L11 FigureCanvasTkCairo.draw(self)
[#18] lib/matplotlib/_afm.py
  L186 _parse_char_metrics(fh)
[#19] lib/matplotlib/backends/backend_qt.py
  L459 FigureCanvasQT.drawRectangle(self, rect)
[#20] lib/matplotlib/backends/backend_gtk3.py
  L248 FigureCanvasGTK3._post_draw(self, widget, ctx)
  L278 FigureCanvasGTK3.on_draw_event(self, widget, ctx)
[#21] lib/matplotlib/collections.py
  L1372 LineCollection.__init__(self, segments, *, zorder=2, **kwargs)
[#22] examples/mplot3d/pathpatch3d.py
  L17 text3d(ax, xyz, s, zdir='z', size=None, angle=0, usetex=False, **kwargs)
[#23] examples/event_handling/pong_sgskip.py
  L193 Game.draw(self)
[#24] lib/matplotlib/lines.py
  L258 Line2D.__str__(self)
[#25] lib/matplotlib/backends/backend_wx.py
  L605 _FigureCanvasWxBase.gui_repaint(self, drawDC=None)
[#26] lib/matplotlib/tri/triinterpolate.py
  L792 _ReducedHCT_Element.get_d2Sidksij2(self, alpha, ecc)
[#27] lib/matplotlib/figure.py
  L994 FigureBase.legend(self, *args, **kwargs)
[#28] lib/mpl_toolkits/mplot3d/proj3d.py
  L75 view_transformation(E, R, V, roll)
```

## Pure 10k model response

```text
REASONING: The error occurs because the `Line3D` object does not have the `_verts3d` attribute after plotting. This suggests that the `Line3D` object is being created but not properly initialized with the necessary data. The issue might be related to how the data is being passed to the `plot` method or how the `Line3D` object is being created.

FILES:
lib/mpl_toolkits/mplot3d/axes3d.py
lib/mpl_toolkits/mplot3d/artist.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/axes/_axes.py
lib/mpl_toolkits/mplot3d/proj3d.py
lib/mpl_toolkits/mplot3d/axis3d.py
lib/matplotlib/figure.py
lib/matplotlib/collections.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist.py
lib/matplotlib/lines.py
lib/matplotlib/artist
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
  L221 line_2d_to_3d(line, zs=0, zdir='z')
  L201 Line3D.get_data_3d(self)
  L496 Path3DCollection.__init__(self, *args, zs=0, zdir='z', depthshade=True, **kwargs)
  L135 Text3D.draw(self, renderer)
  L517 Path3DCollection.draw(self, renderer)
  L252 _path_to_3d_segment_with_codes(path, zs=0, zdir='z')
  L315 line_collection_2d_to_3d(col, zs=0, zdir='z')
  L299 Line3DCollection.do_3d_projection(self)
  L228 _path_to_3d_segment(path, zs=0, zdir='z')
  L331 Patch3D.set_3d_properties(self, verts, zs=0, zdir='z')
  L526 Path3DCollection.set_3d_properties(self, zs, zdir)
  L401 Patch3DCollection.__init__(self, *args, zs=0, zdir='z', depthshade=True, **kwargs)
  L744 Poly3DCollection.set_verts(self, verts, closed=True)
  L362 PathPatch3D.do_3d_projection(self)
  L775 Poly3DCollection.do_3d_projection(self)
  L636 patch_collection_2d_to_3d(col, zs=0, zdir='z', depthshade=True)
  L584 Path3DCollection.do_3d_projection(self)
  L238 _paths_to_3d_segments(paths, zs=0, zdir='z')
  L563 Path3DCollection.set_linewidth(self, lw)
  L267 _paths_to_3d_segments_with_codes(paths, zs=0, zdir='z')
  L339 Patch3D.do_3d_projection(self)
  L292 Line3DCollection.set_segments(self, segments)
  L558 Path3DCollection.set_sizes(self, sizes, dpi=72.0)
  L379 patch_2d_to_3d(patch, z=0, zdir='z')
  L93 Text3D.__init__(self, x=0, y=0, z=0, text='', zdir='z', **kwargs)
  L39 get_dir_vector(zdir)
  L358 PathPatch3D.set_3d_properties(self, path, zs=0, zdir='z')
  L101 Text3D.set_position_3d(self, xyz, zdir=None)
  L153 text_2d_to_3d(obj, z=0, zdir='z')
lib/mpl_toolkits/mplot3d/axes3d.py
  L1249 Axes3D.plot(self, xs, ys, *args, zdir='z', **kwargs)
  L1572 Axes3D.plot_wireframe(self, X, Y, Z, **kwargs)
  L2177 Axes3D.bar(self, left, height, zs=0, zdir='z', *args, **kwargs)
  L2103 Axes3D.scatter(self, xs, ys, zs=0, zdir='z', s=20, c=None, depthshade=True, *args, **kwargs)
  L2773 Axes3D.errorbar(self, x, y, z, zerr=None, yerr=None, xerr=None, fmt='', barsabove=False, errorevery=1, ecolor=None, elinewidth=None, capsize=None, capthick=None, xlolims=False, xuplims=False, ylolims=False, yuplims=False, zlolims=False, zuplims=False, **kwargs)
  L1882 Axes3D.contour(self, X, Y, Z, *args, extend3d=False, stride=5, zdir='z', offset=None, **kwargs)
  L2556 Axes3D.voxels(self, *args, facecolors=None, edgecolors=None, shade=True, lightsource=None, **kwargs)
  L1236 Axes3D.text(self, x, y, z, s, zdir=None, **kwargs)
  L997 Axes3D.format_coord(self, xd, yd)
  L1493 Axes3D._generate_normals(self, polygons)
  L1922 Axes3D.tricontour(self, *args, extend3d=False, stride=5, zdir='z', offset=None, **kwargs)
  L2404 Axes3D.quiver(self, *args, length=1, arrow_length_ratio=0.3, pivot='tail', normalize=False, **kwargs)
  L2067 Axes3D.add_collection3d(self, col, zs=0, zdir='z')
  L1791 Axes3D._3d_extend_contour(self, cset, stride=5)
  L3113 Axes3D.stem(self, x, y, z, *, linefmt='C0-', markerfmt='C0o', basefmt='C3-', bottom=0, label=None, orientation='z')
  L891 Axes3D.mouse_init(self, rotate_btn=1, zoom_btn=3)
  L2231 Axes3D.bar3d(self, x, y, z, dx, dy, dz, color=None, zsort='average', shade=True, lightsource=None, *args, **kwargs)
  L1985 Axes3D.contourf(self, X, Y, Z, *args, zdir='z', offset=None, **kwargs)
  L1690 Axes3D.plot_trisurf(self, *args, color=None, norm=None, vmin=None, vmax=None, lightsource=None, **kwargs)
  L408 Axes3D.draw(self, renderer)
  L2019 Axes3D.tricontourf(self, *args, zdir='z', offset=None, **kwargs)
  L477 Axes3D.set_zmargin(self, m)
  L1842 Axes3D.add_contour_set(self, cset, extend3d=False, stride=5, zdir='z', offset=None)
  L55 Axes3D.__init__(self, fig, rect=None, *args, elev=30, azim=-60, roll=0, sharez=None, proj_type='persp', box_aspect=None, computed_zorder=True, focal_length=None, **kwargs)
  L214 Axes3D._init_axis(self)
lib/matplotlib/artist.py
  L1708 setp(obj, *args, file=None, **kwargs)
  L67 _finalize_rasterization(draw)
lib/matplotlib/cm.py
  L396 ScalarMappable.to_rgba(self, x, alpha=None, bytes=False, norm=True)
lib/mpl_toolkits/mplot3d/axis3d.py
  L142 Axis._init3d(self)
  L261 Axis._get_tickdir(self)
  L281 Axis.draw_pane(self, renderer)
  L299 Axis.draw(self, renderer)
lib/matplotlib/backends/backend_agg.py
  L250 RendererAgg.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
lib/matplotlib/image.py
  L1264 PcolorImage.set_data(self, x, y, A)
  L1113 NonUniformImage.set_data(self, x, y, A)
lib/matplotlib/ticker.py
  L1041 LogFormatter._pprint_val(self, x, d)
examples/user_interfaces/mpl_with_glade3_sgskip.py
  L23 main()
lib/matplotlib/cbook/__init__.py
  L1847 _array_perimeter(arr)
lib/matplotlib/legend_handler.py
  L255 _Line2DHandleList.__getitem__(self, index)
lib/matplotlib/__init__.py
  L769 _rc_params_in_file(fname, transform=lambda x: x, fail_on_error=False)
lib/matplotlib/backends/backend_pdf.py
  L2257 RendererPdf.draw_tex(self, gc, x, y, s, prop, angle, *, mtext=None)
  L2467 GraphicsContextPdf.stroke(self)
  L1609 PdfFile.addGouraudTriangles(self, points, colors)
  L2436 RendererPdf._draw_xobject_glyph(self, font, fontsize, glyph_idx, x, y)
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
  L186 Axes.legend(self, *args, **kwargs)
lib/matplotlib/backends/backend_tkcairo.py
  L11 FigureCanvasTkCairo.draw(self)
lib/matplotlib/_afm.py
  L186 _parse_char_metrics(fh)
lib/matplotlib/backends/backend_qt.py
  L459 FigureCanvasQT.drawRectangle(self, rect)
lib/matplotlib/backends/backend_gtk3.py
  L248 FigureCanvasGTK3._post_draw(self, widget, ctx)
  L278 FigureCanvasGTK3.on_draw_event(self, widget, ctx)
lib/matplotlib/collections.py
  L1372 LineCollection.__init__(self, segments, *, zorder=2, **kwargs)
examples/mplot3d/pathpatch3d.py
  L17 text3d(ax, xyz, s, zdir='z', size=None, angle=0, usetex=False, **kwargs)
examples/event_handling/pong_sgskip.py
  L193 Game.draw(self)
lib/matplotlib/lines.py
  L258 Line2D.__str__(self)
lib/matplotlib/backends/backend_wx.py
  L605 _FigureCanvasWxBase.gui_repaint(self, drawDC=None)
lib/matplotlib/tri/triinterpolate.py
  L792 _ReducedHCT_Element.get_d2Sidksij2(self, alpha, ecc)
lib/matplotlib/figure.py
  L994 FigureBase.legend(self, *args, **kwargs)
lib/mpl_toolkits/mplot3d/proj3d.py
  L75 view_transformation(E, R, V, roll)
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
