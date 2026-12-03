# astropy__astropy-7746 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `astropy/wcs/wcs.py` |
| Gold in BM25 view | ✅ #1 of 20 files |
| View tokens | 3605 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `astropy/wcs/wcs.py` |
| SWE-agent `none` | ✅ | submitted | 9 | `astropy/wcs/wcs.py` |
| SWE-agent `mask` | ✅ | submitted | 25 | `astropy/wcs/wcs.py` |
| SWE-agent `custom` | ✅ | submitted | 11 | `astropy/wcs/wcs.py` |

## Issue

````text
Issue when passing empty lists/arrays to WCS transformations
The following should not fail but instead should return empty lists/arrays:

```
In [1]: from astropy.wcs import WCS

In [2]: wcs = WCS('2MASS_h.fits')

In [3]: wcs.wcs_pix2world([], [], 0)
---------------------------------------------------------------------------
InconsistentAxisTypesError                Traceback (most recent call last)
<ipython-input-3-e2cc0e97941a> in <module>()
----> 1 wcs.wcs_pix2world([], [], 0)

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in wcs_pix2world(self, *args, **kwargs)
   1352         return self._array_converter(
   1353             lambda xy, o: self.wcs.p2s(xy, o)['world'],
-> 1354             'output', *args, **kwargs)
   1355     wcs_pix2world.__doc__ = """
   1356         Transforms pixel coordinates to world coordinates by doing

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in _array_converter(self, func, sky, ra_dec_order, *args)
   1267                     "a 1-D array for each axis, followed by an origin.")
   1268 
-> 1269             return _return_list_of_arrays(axes, origin)
   1270 
   1271         raise TypeError(

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in _return_list_of_arrays(axes, origin)
   1223             if ra_dec_order and sky == 'input':
   1224                 xy = self._denormalize_sky(xy)
-> 1225             output = func(xy, origin)
   1226             if ra_dec_order and sky == 'output':
   1227                 output = self._normalize_sky(output)

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in <lambda>(xy, o)
   1351             raise ValueError("No basic WCS settings were created.")
   1352         return self._array_converter(
-> 1353             lambda xy, o: self.wcs.p2s(xy, o)['world'],
   1354             'output', *args, **kwargs)
   1355     wcs_pix2world.__doc__ = """

InconsistentAxisTypesError: ERROR 4 in wcsp2s() at line 2646 of file cextern/wcslib/C/wcs.c:
ncoord and/or nelem inconsistent with the wcsprm.
```

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] astropy/wcs/wcs.py  ◀ GOLD
  L1349 WCS.wcs_pix2world(self, *args, **kwargs)  ◀ GOLD
    calls: WCS._array_converter  ◀ GOLD
    called by: pixel_to_skycoord, WCSPixel2WorldTransform.transform  ◀ GOLD
  L1208 WCS._array_converter(self, func, sky, *args, ra_dec_order=False)  ◀ GOLD
    called by: WCS.wcs_pix2world, WCS.wcs_world2pix, WCS.all_pix2world  ◀ GOLD
  L2156 WCS.wcs_world2pix(self, *args, **kwargs)  ◀ GOLD
    calls: WCS._array_converter  ◀ GOLD
    called by: WCSWorld2PixelTransform.transform, WCSPixel2WorldTransform.transform  ◀ GOLD
  L1278 WCS.all_pix2world(self, *args, **kwargs)  ◀ GOLD
    calls: WCS._array_converter  ◀ GOLD
    called by: pixel_to_skycoord, WCS.calc_footprint  ◀ GOLD
  L1816 WCS.all_world2pix(self, *args, tolerance=0.0001, maxiter=20, adaptive=False, detect_divergence=True, quiet=False, **kwargs)  ◀ GOLD
    calls: WCS._array_converter, WCS._all_world2pix  ◀ GOLD
    called by: skycoord_to_pixel  ◀ GOLD
  L1179 WCS._normalize_sky(self, sky)  ◀ GOLD
    called by: WCS._array_converter  ◀ GOLD
  L1149 WCS._denormalize_sky(self, sky)  ◀ GOLD
    called by: WCS._array_converter  ◀ GOLD
  L2249 WCS.p4_pix2foc(self, *args)  ◀ GOLD
    calls: WCS._array_converter  ◀ GOLD
  L2307 WCS.sip_pix2foc(self, *args)  ◀ GOLD
    calls: WCS._array_converter  ◀ GOLD
  L2348 WCS.sip_foc2pix(self, *args)  ◀ GOLD
    calls: WCS._array_converter  ◀ GOLD
  L2219 WCS.pix2foc(self, *args)  ◀ GOLD
    calls: WCS._array_converter  ◀ GOLD
    called by: WCS._all_world2pix  ◀ GOLD
  L2846 WCS.dropaxis(self, dropax)  ◀ GOLD
    calls: WCS.sub  ◀ GOLD
  L1418 WCS._all_world2pix(self, world, origin, tolerance, maxiter, adaptive, detect_divergence, quiet)  ◀ GOLD
    calls: WCS.wcs_world2pix, WCS.pix2foc  ◀ GOLD
    called by: WCS.all_world2pix  ◀ GOLD
  L2278 WCS.det2im(self, *args)  ◀ GOLD
    calls: WCS._array_converter  ◀ GOLD
  L3033 WCS.has_celestial(self)  ◀ GOLD
  L3005 WCS.axis_type_names(self)  ◀ GOLD
  L656 WCS.calc_footprint(self, header=None, undistort=True, axes=None, center=True)  ◀ GOLD
    calls: WCS.wcs_pix2world, WCS.all_pix2world  ◀ GOLD
  L3040 WCS.pixel_scale_matrix(self)  ◀ GOLD
  L2735 WCS.get_axis_types(self)  ◀ GOLD
  L2901 WCS.slice(self, view, numpy_order=True)  ◀ GOLD
    calls: WCS.deepcopy, Table.format [astropy/io/votable/tree.py]  ◀ GOLD
    called by: WCS.__getitem__  ◀ GOLD
  L2870 WCS.swapaxes(self, ax0, ax1)  ◀ GOLD
    calls: WCS.sub  ◀ GOLD
  L3061 WCS._as_mpl_axes(self)  ◀ GOLD
  L2991 WCS.__getitem__(self, item)  ◀ GOLD
    calls: WCS.slice  ◀ GOLD
  L2676 WCS._naxis2(self)  ◀ GOLD
  L2893 WCS.reorient_celestial_first(self)  ◀ GOLD
    calls: WCS.sub  ◀ GOLD
  L557 WCS.sub(self, axes=None)  ◀ GOLD
    called by: pixel_to_skycoord, skycoord_to_pixel, WCS.dropaxis  ◀ GOLD
  L3029 WCS.is_celestial(self)  ◀ GOLD
  L3099 find_all_wcs(header, relax=True, keysel=None, fix=True, translate_units='', _do_set=True)  ◀ GOLD
    calls: WCS.fix  ◀ GOLD
    called by: validate  ◀ GOLD
  L3190 validate(source)  ◀ GOLD
    calls: find_all_wcs, Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]  ◀ GOLD
  L511 WCS.__copy__(self)  ◀ GOLD
  L3022 WCS.celestial(self)  ◀ GOLD
    calls: WCS.sub  ◀ GOLD
  L2701 WCS.__repr__(self)  ◀ GOLD
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]  ◀ GOLD
  L2565 WCS._fix_ctype(self, header, add_sip=True, log_message=True)  ◀ GOLD
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]  ◀ GOLD
    called by: WCS.to_header  ◀ GOLD
  L2680 WCS._naxis2(self, value)  ◀ GOLD
  L565 WCS._fix_scamp(self)  ◀ GOLD
    called by: WCS.fix  ◀ GOLD
  L2428 WCS.to_header(self, relax=None, key=None)  ◀ GOLD
    calls: WCS._fix_ctype  ◀ GOLD
    called by: _generate_wcs_and_update_header, WCS.to_fits  ◀ GOLD
  L2832 WCS.__reduce__(self)  ◀ GOLD
    calls: WCS.to_fits  ◀ GOLD
  L2385 WCS.to_fits(self, relax=False, key=None)  ◀ GOLD
    calls: WCS.to_header  ◀ GOLD
    called by: WCS.__reduce__  ◀ GOLD
  L2668 WCS._naxis1(self)  ◀ GOLD
  L520 WCS.__deepcopy__(self, memo)  ◀ GOLD
  L548 WCS.deepcopy(self)  ◀ GOLD
    called by: WCS.slice, WCS.sub  ◀ GOLD
  L1121 WCS._write_sip_kw(self)  ◀ GOLD
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]  ◀ GOLD
    called by: WCS.to_header  ◀ GOLD
  L608 WCS.fix(self, translate_units='', naxis=None)  ◀ GOLD
    calls: WCS._fix_scamp  ◀ GOLD
    called by: find_all_wcs, WCS.__init__  ◀ GOLD
  L3083 __WCS_unpickle__(cls, dct, fits_data)  ◀ GOLD
  L535 WCS.copy(self)  ◀ GOLD
  L791 WCS._read_d2im_old_format(self, header, fobj, axiscorr)  ◀ GOLD
  L358 WCS.__init__(self, header=None, fobj=None, key=' ', minerr=0.0, relax=True, naxis=None, keysel=None, colsel=None, fix=True, translate_units='', _do_set=True)  ◀ GOLD
    calls: WCS.sub, WCS.fix, Table.format [astropy/io/votable/tree.py]  ◀ GOLD
  L2998 WCS.__iter__(self)  ◀ GOLD
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]  ◀ GOLD
  L2672 WCS._naxis1(self, value)  ◀ GOLD
  L2616 WCS.to_header_string(self, relax=None)  ◀ GOLD
    calls: WCS.to_header  ◀ GOLD
[#2] astropy/visualization/wcsaxes/transforms.py
  L92 WCSWorld2PixelTransform.transform(self, world)
    calls: WCS.wcs_world2pix
    called by: CoordinateHelper._update_grid_lines, WCSAxes._display_world_coords
  L156 WCSPixel2WorldTransform.transform(self, pixel)
    calls: WCS.wcs_pix2world, WCS.wcs_world2pix
    called by: CoordinateHelper._update_grid_lines
  L142 WCSPixel2WorldTransform.output_dims(self)
  L115 WCSWorld2PixelTransform.inverted(self)
    called by: WCSAxes.get_transform, CoordinateHelper._update_grid_lines
  L195 WCSPixel2WorldTransform.inverted(self)
    called by: WCSAxes.get_transform, CoordinateHelper._update_grid_lines
  L89 WCSWorld2PixelTransform.input_dims(self)
  L68 WCSWorld2PixelTransform.__init__(self, wcs, slice=None)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]
  L84 WCSWorld2PixelTransform.__eq__(self, other)
  L137 WCSPixel2WorldTransform.__eq__(self, other)
  L129 WCSPixel2WorldTransform.__init__(self, wcs, slice=None)
  L145 WCSPixel2WorldTransform.get_coord_slices(self, xmin, xmax, ymin, ymax, nx, ny)
    calls: WCSPixel2WorldTransform.transform
  L206 CoordinateTransform.__init__(self, input_system, output_system)
    calls: wcs_to_celestial_frame, Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
[#3] astropy/wcs/utils.py
  L565 pixel_to_skycoord(xp, yp, wcs, origin=0, mode='all', cls=None)
    calls: WCS.wcs_pix2world, WCS.all_pix2world
    called by: SkyCoord.from_pixel
  L497 skycoord_to_pixel(coords, wcs, origin=0, mode='all')
    calls: WCS.wcs_world2pix, WCS.all_world2pix
    called by: SkyCoord.to_pixel
  L287 proj_plane_pixel_scales(wcs)
    called by: Cutout2D.__init__
  L331 proj_plane_pixel_area(wcs)
  L216 celestial_frame_to_wcs(frame, projection='TAN')
  L103 _celestial_frame_to_wcs_builtin(frame, projection='TAN')
  L459 non_celestial_pixel_scales(inwcs)
  L178 wcs_to_celestial_frame(wcs)
    called by: pixel_to_skycoord, WCSAxes._get_transform_no_transdata, skycoord_to_pixel
  L45 _wcs_to_celestial_frame_builtin(wcs)
    calls: WCS.sub
  L392 is_proj_plane_distorted(wcs, maxerr=1e-05)
    calls: _has_distortion
  L19 add_stokes_axis_to_wcs(wcs, add_before_ind)
    calls: WCS.sub
  L486 _has_distortion(wcs)
    called by: pixel_to_skycoord, skycoord_to_pixel, is_proj_plane_distorted
[#4] docs/wcs/examples/from_file.py
  L9 load_wcs_from_file(filename)
    calls: WCS.wcs_pix2world, WCS.wcs_world2pix
[#5] astropy/visualization/wcsaxes/core.py
  L525 WCSAxes._get_transform_no_transdata(self, frame)
    calls: wcs_to_celestial_frame
    called by: WCSAxes.get_transform
  L492 WCSAxes.get_transform(self, frame)
    calls: WCSAxes._get_transform_no_transdata, WCSWorld2PixelTransform.inverted, WCSPixel2WorldTransform.inverted
  L165 WCSAxes.imshow(self, X, *args, **kwargs)
  L98 WCSAxes.__init__(self, fig, rect, wcs=None, transform=None, coord_meta=None, transData=None, slices=None, frame_class=RectangularFrame, **kwargs)
  L257 WCSAxes.plot_coord(self, *args, **kwargs)
    calls: WCSAxes.get_transform
  L122 WCSAxes._display_world_coords(self, x, y)
    calls: WCSWorld2PixelTransform.transform, WCSPixel2WorldTransform.transform, Table.format [astropy/io/votable/tree.py]
[#6] astropy/wcs/_docutil.py
  L52 RA_DEC_ORDER(indent=0)
  L17 TWO_OR_MORE_ARGS(naxis, indent=0)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]
  L42 ORIGIN(indent=0)
[#7] astropy/coordinates/sky_coordinate.py
  L1388 SkyCoord.to_pixel(self, wcs, origin=0, mode='all')
    calls: skycoord_to_pixel
  L1415 SkyCoord.from_pixel(cls, xp, yp, wcs, origin=0, mode='all')
    calls: pixel_to_skycoord
[#8] astropy/nddata/utils.py
  L655 Cutout2D.__init__(self, data, position, size, wcs=None, mode='trim', fill_value=np.nan, copy=False)
    calls: skycoord_to_pixel, proj_plane_pixel_scales
[#9] astropy/visualization/wcsaxes/coordinate_helpers.py
  L747 CoordinateHelper._update_grid_lines(self)
    calls: WCSWorld2PixelTransform.transform, WCSPixel2WorldTransform.transform, WCSWorld2PixelTransform.inverted
  L793 CoordinateHelper._get_gridline(self, xy_world, pixel, xy_world_round)
    called by: CoordinateHelper._update_grid_lines
[#10] astropy/nddata/nddata.py
  L267 NDData.wcs(self)
    overrides: NDDataBase.wcs
[#11] astropy/nddata/nddata_base.py
  L50 NDDataBase.wcs(self)
[#12] astropy/visualization/wcsaxes/coordinates_map.py
  L62 CoordinatesMap.__init__(self, axes, wcs=None, transform=None, coord_meta=None, slice=None, frame_class=RectangularFrame, previous_frame_path=None)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]
[#13] astropy/nddata/mixins/ndslicing.py
  L116 NDSlicingMixin._slice_wcs(self, item)
[#14] astropy/nddata/mixins/ndarithmetic.py
  L441 NDArithmeticMixin._arithmetic_wcs(self, operation, operand, compare_wcs, **kwds)
    called by: NDArithmeticMixin._arithmetic
  L164 NDArithmeticMixin._arithmetic(self, operation, operand, propagate_uncertainties=True, handle_mask=np.logical_or, handle_meta=None, uncertainty_correlation=0, compare_wcs='first_found', **kwds)
    calls: NDArithmeticMixin._arithmetic_wcs, Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
[#15] astropy/nddata/ccddata.py
  L386 _generate_wcs_and_update_header(hdr)
    calls: WCS.to_header, Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
  L177 CCDData.wcs(self)
  L225 CCDData.to_hdu(self, hdu_mask='MASK', hdu_uncertainty='UNCERT', hdu_flags=None, wcs_relax=True)
    calls: WCS.to_header
[#16] astropy/wcs/setup_package.py
  L300 get_package_data()
  L238 get_extensions()
[#17] astropy/io/votable/tree.py
  [bridge] L2109 Table.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L2126 Table.format(self, format)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
[#18] astropy/table/column.py
  [bridge] L408 BaseColumn.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L416 BaseColumn.format(self, format_string)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
[#19] astropy/time/core.py
  [bridge] L541 Time.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L558 Time.format(self, format)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
[#20] astropy/visualization/wcsaxes/formatter_locator.py
  [bridge] L200 AngleFormatterLocator.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L204 AngleFormatterLocator.format(self, value)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L481 ScalarFormatterLocator.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L485 ScalarFormatterLocator.format(self, value)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
```

## Pure 10k model response

```text
REASONING: The error occurs because the `WCS` class does not handle empty lists/arrays correctly when performing pixel-to-world transformations. This is likely due to a missing check or incorrect handling of the input dimensions.

FILES:
astropy/wcs/wcs.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Issue when passing empty lists/arrays to WCS transformations
The following should not fail but instead should return empty lists/arrays:

```
In [1]: from astropy.wcs import WCS

In [2]: wcs = WCS('2MASS_h.fits')

In [3]: wcs.wcs_pix2world([], [], 0)
---------------------------------------------------------------------------
InconsistentAxisTypesError                Traceback (most recent call last)
<ipython-input-3-e2cc0e97941a> in <module>()
----> 1 wcs.wcs_pix2world([], [], 0)

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in wcs_pix2world(self, *args, **kwargs)
   1352         return self._array_converter(
   1353             lambda xy, o: self.wcs.p2s(xy, o)['world'],
-> 1354             'output', *args, **kwargs)
   1355     wcs_pix2world.__doc__ = """
   1356         Transforms pixel coordinates to world coordinates by doing

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in _array_converter(self, func, sky, ra_dec_order, *args)
   1267                     "a 1-D array for each axis, followed by an origin.")
   1268 
-> 1269             return _return_list_of_arrays(axes, origin)
   1270 
   1271         raise TypeError(

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in _return_list_of_arrays(axes, origin)
   1223             if ra_dec_order and sky == 'input':
   1224                 xy = self._denormalize_sky(xy)
-> 1225             output = func(xy, origin)
   1226             if ra_dec_order and sky == 'output':
   1227                 output = self._normalize_sky(output)

~/Dropbox/Code/Astropy/astropy/astropy/wcs/wcs.py in <lambda>(xy, o)
   1351             raise ValueError("No basic WCS settings were created.")
   1352         return self._array_converter(
-> 1353             lambda xy, o: self.wcs.p2s(xy, o)['world'],
   1354             'output', *args, **kwargs)
   1355     wcs_pix2world.__doc__ = """

InconsistentAxisTypesError: ERROR 4 in wcsp2s() at line 2646 of file cextern/wcslib/C/wcs.c:
ncoord and/or nelem inconsistent with the wcsprm.
```

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
astropy/wcs/wcs.py
  L1349 WCS.wcs_pix2world(self, *args, **kwargs)
    calls: WCS._array_converter
    called by: pixel_to_skycoord, WCSPixel2WorldTransform.transform
  L1208 WCS._array_converter(self, func, sky, *args, ra_dec_order=False)
    called by: WCS.wcs_pix2world, WCS.wcs_world2pix, WCS.all_pix2world
  L2156 WCS.wcs_world2pix(self, *args, **kwargs)
    calls: WCS._array_converter
    called by: WCSWorld2PixelTransform.transform, WCSPixel2WorldTransform.transform
  L1278 WCS.all_pix2world(self, *args, **kwargs)
    calls: WCS._array_converter
    called by: pixel_to_skycoord, WCS.calc_footprint
  L1816 WCS.all_world2pix(self, *args, tolerance=0.0001, maxiter=20, adaptive=False, detect_divergence=True, quiet=False, **kwargs)
    calls: WCS._array_converter, WCS._all_world2pix
    called by: skycoord_to_pixel
  L1179 WCS._normalize_sky(self, sky)
    called by: WCS._array_converter
  L1149 WCS._denormalize_sky(self, sky)
    called by: WCS._array_converter
  L2249 WCS.p4_pix2foc(self, *args)
    calls: WCS._array_converter
  L2307 WCS.sip_pix2foc(self, *args)
    calls: WCS._array_converter
  L2348 WCS.sip_foc2pix(self, *args)
    calls: WCS._array_converter
  L2219 WCS.pix2foc(self, *args)
    calls: WCS._array_converter
    called by: WCS._all_world2pix
  L2846 WCS.dropaxis(self, dropax)
    calls: WCS.sub
  L1418 WCS._all_world2pix(self, world, origin, tolerance, maxiter, adaptive, detect_divergence, quiet)
    calls: WCS.wcs_world2pix, WCS.pix2foc
    called by: WCS.all_world2pix
  L2278 WCS.det2im(self, *args)
    calls: WCS._array_converter
  L3033 WCS.has_celestial(self)
  L3005 WCS.axis_type_names(self)
  L656 WCS.calc_footprint(self, header=None, undistort=True, axes=None, center=True)
    calls: WCS.wcs_pix2world, WCS.all_pix2world
  L3040 WCS.pixel_scale_matrix(self)
  L2735 WCS.get_axis_types(self)
  L2901 WCS.slice(self, view, numpy_order=True)
    calls: WCS.deepcopy, Table.format [astropy/io/votable/tree.py]
    called by: WCS.__getitem__
  L2870 WCS.swapaxes(self, ax0, ax1)
    calls: WCS.sub
  L3061 WCS._as_mpl_axes(self)
  L2991 WCS.__getitem__(self, item)
    calls: WCS.slice
  L2676 WCS._naxis2(self)
  L2893 WCS.reorient_celestial_first(self)
    calls: WCS.sub
  L557 WCS.sub(self, axes=None)
    called by: pixel_to_skycoord, skycoord_to_pixel, WCS.dropaxis
  L3029 WCS.is_celestial(self)
  L3099 find_all_wcs(header, relax=True, keysel=None, fix=True, translate_units='', _do_set=True)
    calls: WCS.fix
    called by: validate
  L3190 validate(source)
    calls: find_all_wcs, Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
  L511 WCS.__copy__(self)
  L3022 WCS.celestial(self)
    calls: WCS.sub
  L2701 WCS.__repr__(self)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]
  L2565 WCS._fix_ctype(self, header, add_sip=True, log_message=True)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
    called by: WCS.to_header
  L2680 WCS._naxis2(self, value)
  L565 WCS._fix_scamp(self)
    called by: WCS.fix
  L2428 WCS.to_header(self, relax=None, key=None)
    calls: WCS._fix_ctype
    called by: _generate_wcs_and_update_header, WCS.to_fits
  L2832 WCS.__reduce__(self)
    calls: WCS.to_fits
  L2385 WCS.to_fits(self, relax=False, key=None)
    calls: WCS.to_header
    called by: WCS.__reduce__
  L2668 WCS._naxis1(self)
  L520 WCS.__deepcopy__(self, memo)
  L548 WCS.deepcopy(self)
    called by: WCS.slice, WCS.sub
  L1121 WCS._write_sip_kw(self)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
    called by: WCS.to_header
  L608 WCS.fix(self, translate_units='', naxis=None)
    calls: WCS._fix_scamp
    called by: find_all_wcs, WCS.__init__
  L3083 __WCS_unpickle__(cls, dct, fits_data)
  L535 WCS.copy(self)
  L791 WCS._read_d2im_old_format(self, header, fobj, axiscorr)
  L358 WCS.__init__(self, header=None, fobj=None, key=' ', minerr=0.0, relax=True, naxis=None, keysel=None, colsel=None, fix=True, translate_units='', _do_set=True)
    calls: WCS.sub, WCS.fix, Table.format [astropy/io/votable/tree.py]
  L2998 WCS.__iter__(self)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]
  L2672 WCS._naxis1(self, value)
  L2616 WCS.to_header_string(self, relax=None)
    calls: WCS.to_header
astropy/visualization/wcsaxes/transforms.py
  L92 WCSWorld2PixelTransform.transform(self, world)
    calls: WCS.wcs_world2pix
    called by: CoordinateHelper._update_grid_lines, WCSAxes._display_world_coords
  L156 WCSPixel2WorldTransform.transform(self, pixel)
    calls: WCS.wcs_pix2world, WCS.wcs_world2pix
    called by: CoordinateHelper._update_grid_lines
  L142 WCSPixel2WorldTransform.output_dims(self)
  L115 WCSWorld2PixelTransform.inverted(self)
    called by: WCSAxes.get_transform, CoordinateHelper._update_grid_lines
  L195 WCSPixel2WorldTransform.inverted(self)
    called by: WCSAxes.get_transform, CoordinateHelper._update_grid_lines
  L89 WCSWorld2PixelTransform.input_dims(self)
  L68 WCSWorld2PixelTransform.__init__(self, wcs, slice=None)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]
  L84 WCSWorld2PixelTransform.__eq__(self, other)
  L137 WCSPixel2WorldTransform.__eq__(self, other)
  L129 WCSPixel2WorldTransform.__init__(self, wcs, slice=None)
  L145 WCSPixel2WorldTransform.get_coord_slices(self, xmin, xmax, ymin, ymax, nx, ny)
    calls: WCSPixel2WorldTransform.transform
  L206 CoordinateTransform.__init__(self, input_system, output_system)
    calls: wcs_to_celestial_frame, Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
astropy/wcs/utils.py
  L565 pixel_to_skycoord(xp, yp, wcs, origin=0, mode='all', cls=None)
    calls: WCS.wcs_pix2world, WCS.all_pix2world
    called by: SkyCoord.from_pixel
  L497 skycoord_to_pixel(coords, wcs, origin=0, mode='all')
    calls: WCS.wcs_world2pix, WCS.all_world2pix
    called by: SkyCoord.to_pixel
  L287 proj_plane_pixel_scales(wcs)
    called by: Cutout2D.__init__
  L331 proj_plane_pixel_area(wcs)
  L216 celestial_frame_to_wcs(frame, projection='TAN')
  L103 _celestial_frame_to_wcs_builtin(frame, projection='TAN')
  L459 non_celestial_pixel_scales(inwcs)
  L178 wcs_to_celestial_frame(wcs)
    called by: pixel_to_skycoord, WCSAxes._get_transform_no_transdata, skycoord_to_pixel
  L45 _wcs_to_celestial_frame_builtin(wcs)
    calls: WCS.sub
  L392 is_proj_plane_distorted(wcs, maxerr=1e-05)
    calls: _has_distortion
  L19 add_stokes_axis_to_wcs(wcs, add_before_ind)
    calls: WCS.sub
  L486 _has_distortion(wcs)
    called by: pixel_to_skycoord, skycoord_to_pixel, is_proj_plane_distorted
docs/wcs/examples/from_file.py
  L9 load_wcs_from_file(filename)
    calls: WCS.wcs_pix2world, WCS.wcs_world2pix
astropy/visualization/wcsaxes/core.py
  L525 WCSAxes._get_transform_no_transdata(self, frame)
    calls: wcs_to_celestial_frame
    called by: WCSAxes.get_transform
  L492 WCSAxes.get_transform(self, frame)
    calls: WCSAxes._get_transform_no_transdata, WCSWorld2PixelTransform.inverted, WCSPixel2WorldTransform.inverted
  L165 WCSAxes.imshow(self, X, *args, **kwargs)
  L98 WCSAxes.__init__(self, fig, rect, wcs=None, transform=None, coord_meta=None, transData=None, slices=None, frame_class=RectangularFrame, **kwargs)
  L257 WCSAxes.plot_coord(self, *args, **kwargs)
    calls: WCSAxes.get_transform
  L122 WCSAxes._display_world_coords(self, x, y)
    calls: WCSWorld2PixelTransform.transform, WCSPixel2WorldTransform.transform, Table.format [astropy/io/votable/tree.py]
astropy/wcs/_docutil.py
  L52 RA_DEC_ORDER(indent=0)
  L17 TWO_OR_MORE_ARGS(naxis, indent=0)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]
  L42 ORIGIN(indent=0)
astropy/coordinates/sky_coordinate.py
  L1388 SkyCoord.to_pixel(self, wcs, origin=0, mode='all')
    calls: skycoord_to_pixel
  L1415 SkyCoord.from_pixel(cls, xp, yp, wcs, origin=0, mode='all')
    calls: pixel_to_skycoord
astropy/nddata/utils.py
  L655 Cutout2D.__init__(self, data, position, size, wcs=None, mode='trim', fill_value=np.nan, copy=False)
    calls: skycoord_to_pixel, proj_plane_pixel_scales
astropy/visualization/wcsaxes/coordinate_helpers.py
  L747 CoordinateHelper._update_grid_lines(self)
    calls: WCSWorld2PixelTransform.transform, WCSPixel2WorldTransform.transform, WCSWorld2PixelTransform.inverted
  L793 CoordinateHelper._get_gridline(self, xy_world, pixel, xy_world_round)
    called by: CoordinateHelper._update_grid_lines
astropy/nddata/nddata.py
  L267 NDData.wcs(self)
    overrides: NDDataBase.wcs
astropy/nddata/nddata_base.py
  L50 NDDataBase.wcs(self)
astropy/visualization/wcsaxes/coordinates_map.py
  L62 CoordinatesMap.__init__(self, axes, wcs=None, transform=None, coord_meta=None, slice=None, frame_class=RectangularFrame, previous_frame_path=None)
    calls: Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py], BaseColumn.format [astropy/table/column.py]
astropy/nddata/mixins/ndslicing.py
  L116 NDSlicingMixin._slice_wcs(self, item)
astropy/nddata/mixins/ndarithmetic.py
  L441 NDArithmeticMixin._arithmetic_wcs(self, operation, operand, compare_wcs, **kwds)
    called by: NDArithmeticMixin._arithmetic
  L164 NDArithmeticMixin._arithmetic(self, operation, operand, propagate_uncertainties=True, handle_mask=np.logical_or, handle_meta=None, uncertainty_correlation=0, compare_wcs='first_found', **kwds)
    calls: NDArithmeticMixin._arithmetic_wcs, Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
astropy/nddata/ccddata.py
  L386 _generate_wcs_and_update_header(hdr)
    calls: WCS.to_header, Table.format [astropy/io/votable/tree.py], Table.format [astropy/io/votable/tree.py]
  L177 CCDData.wcs(self)
  L225 CCDData.to_hdu(self, hdu_mask='MASK', hdu_uncertainty='UNCERT', hdu_flags=None, wcs_relax=True)
    calls: WCS.to_header
astropy/wcs/setup_package.py
  L300 get_package_data()
  L238 get_extensions()
astropy/io/votable/tree.py
  [bridge] L2109 Table.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L2126 Table.format(self, format)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
astropy/table/column.py
  [bridge] L408 BaseColumn.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L416 BaseColumn.format(self, format_string)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
astropy/time/core.py
  [bridge] L541 Time.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L558 Time.format(self, format)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
astropy/visualization/wcsaxes/formatter_locator.py
  [bridge] L200 AngleFormatterLocator.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L204 AngleFormatterLocator.format(self, value)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L481 ScalarFormatterLocator.format(self)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
  [bridge] L485 ScalarFormatterLocator.format(self, value)
    called by: WCS._array_converter, WCS._all_world2pix, WCSWorld2PixelTransform.__init__
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
