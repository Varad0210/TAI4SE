# astropy__astropy-7746 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `astropy/wcs/wcs.py` |
| Gold in BM25 view | ✅ #1 of 16 files |
| View tokens | 1849 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `astropy/wcs/wcs.py` |
| SWE-agent `none` | ✅ | submitted | 6 | `astropy/wcs/wcs.py` |
| SWE-agent `mask` | ✅ | submitted | 17 | `astropy/wcs/wcs.py` |
| SWE-agent `custom` | ✅ | submitted | 6 | `astropy/wcs/wcs.py` |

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

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] astropy/wcs/wcs.py  ◀ GOLD
  L1349 WCS.wcs_pix2world(self, *args, **kwargs)  ◀ GOLD
  L1208 WCS._array_converter(self, func, sky, *args, ra_dec_order=False)  ◀ GOLD
  L2156 WCS.wcs_world2pix(self, *args, **kwargs)  ◀ GOLD
  L1278 WCS.all_pix2world(self, *args, **kwargs)  ◀ GOLD
  L1816 WCS.all_world2pix(self, *args, tolerance=0.0001, maxiter=20, adaptive=False, detect_divergence=True, quiet=False, **kwargs)  ◀ GOLD
  L1179 WCS._normalize_sky(self, sky)  ◀ GOLD
  L1149 WCS._denormalize_sky(self, sky)  ◀ GOLD
  L2249 WCS.p4_pix2foc(self, *args)  ◀ GOLD
  L2307 WCS.sip_pix2foc(self, *args)  ◀ GOLD
  L2348 WCS.sip_foc2pix(self, *args)  ◀ GOLD
  L2219 WCS.pix2foc(self, *args)  ◀ GOLD
  L2846 WCS.dropaxis(self, dropax)  ◀ GOLD
  L1418 WCS._all_world2pix(self, world, origin, tolerance, maxiter, adaptive, detect_divergence, quiet)  ◀ GOLD
  L2278 WCS.det2im(self, *args)  ◀ GOLD
  L3033 WCS.has_celestial(self)  ◀ GOLD
  L3005 WCS.axis_type_names(self)  ◀ GOLD
  L656 WCS.calc_footprint(self, header=None, undistort=True, axes=None, center=True)  ◀ GOLD
  L3040 WCS.pixel_scale_matrix(self)  ◀ GOLD
  L2735 WCS.get_axis_types(self)  ◀ GOLD
  L2901 WCS.slice(self, view, numpy_order=True)  ◀ GOLD
  L2870 WCS.swapaxes(self, ax0, ax1)  ◀ GOLD
  L3061 WCS._as_mpl_axes(self)  ◀ GOLD
  L2991 WCS.__getitem__(self, item)  ◀ GOLD
  L2676 WCS._naxis2(self)  ◀ GOLD
  L2893 WCS.reorient_celestial_first(self)  ◀ GOLD
  L557 WCS.sub(self, axes=None)  ◀ GOLD
  L3029 WCS.is_celestial(self)  ◀ GOLD
  L3099 find_all_wcs(header, relax=True, keysel=None, fix=True, translate_units='', _do_set=True)  ◀ GOLD
  L3190 validate(source)  ◀ GOLD
  L511 WCS.__copy__(self)  ◀ GOLD
  L3022 WCS.celestial(self)  ◀ GOLD
  L2701 WCS.__repr__(self)  ◀ GOLD
  L2565 WCS._fix_ctype(self, header, add_sip=True, log_message=True)  ◀ GOLD
  L2680 WCS._naxis2(self, value)  ◀ GOLD
  L565 WCS._fix_scamp(self)  ◀ GOLD
  L2428 WCS.to_header(self, relax=None, key=None)  ◀ GOLD
  L2832 WCS.__reduce__(self)  ◀ GOLD
  L2385 WCS.to_fits(self, relax=False, key=None)  ◀ GOLD
  L2668 WCS._naxis1(self)  ◀ GOLD
  L520 WCS.__deepcopy__(self, memo)  ◀ GOLD
  L548 WCS.deepcopy(self)  ◀ GOLD
  L1121 WCS._write_sip_kw(self)  ◀ GOLD
  L608 WCS.fix(self, translate_units='', naxis=None)  ◀ GOLD
  L3083 __WCS_unpickle__(cls, dct, fits_data)  ◀ GOLD
  L535 WCS.copy(self)  ◀ GOLD
  L791 WCS._read_d2im_old_format(self, header, fobj, axiscorr)  ◀ GOLD
  L358 WCS.__init__(self, header=None, fobj=None, key=' ', minerr=0.0, relax=True, naxis=None, keysel=None, colsel=None, fix=True, translate_units='', _do_set=True)  ◀ GOLD
  L2998 WCS.__iter__(self)  ◀ GOLD
  L2672 WCS._naxis1(self, value)  ◀ GOLD
  L2616 WCS.to_header_string(self, relax=None)  ◀ GOLD
[#2] astropy/visualization/wcsaxes/transforms.py
  L92 WCSWorld2PixelTransform.transform(self, world)
  L156 WCSPixel2WorldTransform.transform(self, pixel)
  L142 WCSPixel2WorldTransform.output_dims(self)
  L115 WCSWorld2PixelTransform.inverted(self)
  L195 WCSPixel2WorldTransform.inverted(self)
  L89 WCSWorld2PixelTransform.input_dims(self)
  L68 WCSWorld2PixelTransform.__init__(self, wcs, slice=None)
  L84 WCSWorld2PixelTransform.__eq__(self, other)
  L137 WCSPixel2WorldTransform.__eq__(self, other)
  L129 WCSPixel2WorldTransform.__init__(self, wcs, slice=None)
  L145 WCSPixel2WorldTransform.get_coord_slices(self, xmin, xmax, ymin, ymax, nx, ny)
  L206 CoordinateTransform.__init__(self, input_system, output_system)
[#3] astropy/wcs/utils.py
  L565 pixel_to_skycoord(xp, yp, wcs, origin=0, mode='all', cls=None)
  L497 skycoord_to_pixel(coords, wcs, origin=0, mode='all')
  L287 proj_plane_pixel_scales(wcs)
  L331 proj_plane_pixel_area(wcs)
  L216 celestial_frame_to_wcs(frame, projection='TAN')
  L103 _celestial_frame_to_wcs_builtin(frame, projection='TAN')
  L459 non_celestial_pixel_scales(inwcs)
  L178 wcs_to_celestial_frame(wcs)
  L45 _wcs_to_celestial_frame_builtin(wcs)
  L392 is_proj_plane_distorted(wcs, maxerr=1e-05)
  L19 add_stokes_axis_to_wcs(wcs, add_before_ind)
  L486 _has_distortion(wcs)
[#4] docs/wcs/examples/from_file.py
  L9 load_wcs_from_file(filename)
[#5] astropy/visualization/wcsaxes/core.py
  L525 WCSAxes._get_transform_no_transdata(self, frame)
  L492 WCSAxes.get_transform(self, frame)
  L165 WCSAxes.imshow(self, X, *args, **kwargs)
  L98 WCSAxes.__init__(self, fig, rect, wcs=None, transform=None, coord_meta=None, transData=None, slices=None, frame_class=RectangularFrame, **kwargs)
  L257 WCSAxes.plot_coord(self, *args, **kwargs)
  L122 WCSAxes._display_world_coords(self, x, y)
[#6] astropy/wcs/_docutil.py
  L52 RA_DEC_ORDER(indent=0)
  L17 TWO_OR_MORE_ARGS(naxis, indent=0)
  L42 ORIGIN(indent=0)
[#7] astropy/coordinates/sky_coordinate.py
  L1388 SkyCoord.to_pixel(self, wcs, origin=0, mode='all')
  L1415 SkyCoord.from_pixel(cls, xp, yp, wcs, origin=0, mode='all')
[#8] astropy/nddata/utils.py
  L655 Cutout2D.__init__(self, data, position, size, wcs=None, mode='trim', fill_value=np.nan, copy=False)
[#9] astropy/visualization/wcsaxes/coordinate_helpers.py
  L747 CoordinateHelper._update_grid_lines(self)
  L793 CoordinateHelper._get_gridline(self, xy_world, pixel, xy_world_round)
[#10] astropy/nddata/nddata.py
  L267 NDData.wcs(self)
[#11] astropy/nddata/nddata_base.py
  L50 NDDataBase.wcs(self)
[#12] astropy/visualization/wcsaxes/coordinates_map.py
  L62 CoordinatesMap.__init__(self, axes, wcs=None, transform=None, coord_meta=None, slice=None, frame_class=RectangularFrame, previous_frame_path=None)
[#13] astropy/nddata/mixins/ndslicing.py
  L116 NDSlicingMixin._slice_wcs(self, item)
[#14] astropy/nddata/mixins/ndarithmetic.py
  L441 NDArithmeticMixin._arithmetic_wcs(self, operation, operand, compare_wcs, **kwds)
  L164 NDArithmeticMixin._arithmetic(self, operation, operand, propagate_uncertainties=True, handle_mask=np.logical_or, handle_meta=None, uncertainty_correlation=0, compare_wcs='first_found', **kwds)
[#15] astropy/nddata/ccddata.py
  L386 _generate_wcs_and_update_header(hdr)
  L177 CCDData.wcs(self)
  L225 CCDData.to_hdu(self, hdu_mask='MASK', hdu_uncertainty='UNCERT', hdu_flags=None, wcs_relax=True)
[#16] astropy/wcs/setup_package.py
  L300 get_package_data()
  L238 get_extensions()
```

## Pure 10k model response

```text
REASONING: The error occurs in the `wcs_pix2world` method of the `WCS` class, which handles the transformation from pixel coordinates to world coordinates. The issue arises because the method does not handle empty lists or arrays correctly, leading to an `InconsistentAxisTypesError`.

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
  L1208 WCS._array_converter(self, func, sky, *args, ra_dec_order=False)
  L2156 WCS.wcs_world2pix(self, *args, **kwargs)
  L1278 WCS.all_pix2world(self, *args, **kwargs)
  L1816 WCS.all_world2pix(self, *args, tolerance=0.0001, maxiter=20, adaptive=False, detect_divergence=True, quiet=False, **kwargs)
  L1179 WCS._normalize_sky(self, sky)
  L1149 WCS._denormalize_sky(self, sky)
  L2249 WCS.p4_pix2foc(self, *args)
  L2307 WCS.sip_pix2foc(self, *args)
  L2348 WCS.sip_foc2pix(self, *args)
  L2219 WCS.pix2foc(self, *args)
  L2846 WCS.dropaxis(self, dropax)
  L1418 WCS._all_world2pix(self, world, origin, tolerance, maxiter, adaptive, detect_divergence, quiet)
  L2278 WCS.det2im(self, *args)
  L3033 WCS.has_celestial(self)
  L3005 WCS.axis_type_names(self)
  L656 WCS.calc_footprint(self, header=None, undistort=True, axes=None, center=True)
  L3040 WCS.pixel_scale_matrix(self)
  L2735 WCS.get_axis_types(self)
  L2901 WCS.slice(self, view, numpy_order=True)
  L2870 WCS.swapaxes(self, ax0, ax1)
  L3061 WCS._as_mpl_axes(self)
  L2991 WCS.__getitem__(self, item)
  L2676 WCS._naxis2(self)
  L2893 WCS.reorient_celestial_first(self)
  L557 WCS.sub(self, axes=None)
  L3029 WCS.is_celestial(self)
  L3099 find_all_wcs(header, relax=True, keysel=None, fix=True, translate_units='', _do_set=True)
  L3190 validate(source)
  L511 WCS.__copy__(self)
  L3022 WCS.celestial(self)
  L2701 WCS.__repr__(self)
  L2565 WCS._fix_ctype(self, header, add_sip=True, log_message=True)
  L2680 WCS._naxis2(self, value)
  L565 WCS._fix_scamp(self)
  L2428 WCS.to_header(self, relax=None, key=None)
  L2832 WCS.__reduce__(self)
  L2385 WCS.to_fits(self, relax=False, key=None)
  L2668 WCS._naxis1(self)
  L520 WCS.__deepcopy__(self, memo)
  L548 WCS.deepcopy(self)
  L1121 WCS._write_sip_kw(self)
  L608 WCS.fix(self, translate_units='', naxis=None)
  L3083 __WCS_unpickle__(cls, dct, fits_data)
  L535 WCS.copy(self)
  L791 WCS._read_d2im_old_format(self, header, fobj, axiscorr)
  L358 WCS.__init__(self, header=None, fobj=None, key=' ', minerr=0.0, relax=True, naxis=None, keysel=None, colsel=None, fix=True, translate_units='', _do_set=True)
  L2998 WCS.__iter__(self)
  L2672 WCS._naxis1(self, value)
  L2616 WCS.to_header_string(self, relax=None)
astropy/visualization/wcsaxes/transforms.py
  L92 WCSWorld2PixelTransform.transform(self, world)
  L156 WCSPixel2WorldTransform.transform(self, pixel)
  L142 WCSPixel2WorldTransform.output_dims(self)
  L115 WCSWorld2PixelTransform.inverted(self)
  L195 WCSPixel2WorldTransform.inverted(self)
  L89 WCSWorld2PixelTransform.input_dims(self)
  L68 WCSWorld2PixelTransform.__init__(self, wcs, slice=None)
  L84 WCSWorld2PixelTransform.__eq__(self, other)
  L137 WCSPixel2WorldTransform.__eq__(self, other)
  L129 WCSPixel2WorldTransform.__init__(self, wcs, slice=None)
  L145 WCSPixel2WorldTransform.get_coord_slices(self, xmin, xmax, ymin, ymax, nx, ny)
  L206 CoordinateTransform.__init__(self, input_system, output_system)
astropy/wcs/utils.py
  L565 pixel_to_skycoord(xp, yp, wcs, origin=0, mode='all', cls=None)
  L497 skycoord_to_pixel(coords, wcs, origin=0, mode='all')
  L287 proj_plane_pixel_scales(wcs)
  L331 proj_plane_pixel_area(wcs)
  L216 celestial_frame_to_wcs(frame, projection='TAN')
  L103 _celestial_frame_to_wcs_builtin(frame, projection='TAN')
  L459 non_celestial_pixel_scales(inwcs)
  L178 wcs_to_celestial_frame(wcs)
  L45 _wcs_to_celestial_frame_builtin(wcs)
  L392 is_proj_plane_distorted(wcs, maxerr=1e-05)
  L19 add_stokes_axis_to_wcs(wcs, add_before_ind)
  L486 _has_distortion(wcs)
docs/wcs/examples/from_file.py
  L9 load_wcs_from_file(filename)
astropy/visualization/wcsaxes/core.py
  L525 WCSAxes._get_transform_no_transdata(self, frame)
  L492 WCSAxes.get_transform(self, frame)
  L165 WCSAxes.imshow(self, X, *args, **kwargs)
  L98 WCSAxes.__init__(self, fig, rect, wcs=None, transform=None, coord_meta=None, transData=None, slices=None, frame_class=RectangularFrame, **kwargs)
  L257 WCSAxes.plot_coord(self, *args, **kwargs)
  L122 WCSAxes._display_world_coords(self, x, y)
astropy/wcs/_docutil.py
  L52 RA_DEC_ORDER(indent=0)
  L17 TWO_OR_MORE_ARGS(naxis, indent=0)
  L42 ORIGIN(indent=0)
astropy/coordinates/sky_coordinate.py
  L1388 SkyCoord.to_pixel(self, wcs, origin=0, mode='all')
  L1415 SkyCoord.from_pixel(cls, xp, yp, wcs, origin=0, mode='all')
astropy/nddata/utils.py
  L655 Cutout2D.__init__(self, data, position, size, wcs=None, mode='trim', fill_value=np.nan, copy=False)
astropy/visualization/wcsaxes/coordinate_helpers.py
  L747 CoordinateHelper._update_grid_lines(self)
  L793 CoordinateHelper._get_gridline(self, xy_world, pixel, xy_world_round)
astropy/nddata/nddata.py
  L267 NDData.wcs(self)
astropy/nddata/nddata_base.py
  L50 NDDataBase.wcs(self)
astropy/visualization/wcsaxes/coordinates_map.py
  L62 CoordinatesMap.__init__(self, axes, wcs=None, transform=None, coord_meta=None, slice=None, frame_class=RectangularFrame, previous_frame_path=None)
astropy/nddata/mixins/ndslicing.py
  L116 NDSlicingMixin._slice_wcs(self, item)
astropy/nddata/mixins/ndarithmetic.py
  L441 NDArithmeticMixin._arithmetic_wcs(self, operation, operand, compare_wcs, **kwds)
  L164 NDArithmeticMixin._arithmetic(self, operation, operand, propagate_uncertainties=True, handle_mask=np.logical_or, handle_meta=None, uncertainty_correlation=0, compare_wcs='first_found', **kwds)
astropy/nddata/ccddata.py
  L386 _generate_wcs_and_update_header(hdr)
  L177 CCDData.wcs(self)
  L225 CCDData.to_hdu(self, hdu_mask='MASK', hdu_uncertainty='UNCERT', hdu_flags=None, wcs_relax=True)
astropy/wcs/setup_package.py
  L300 get_package_data()
  L238 get_extensions()
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
