# مكتبة kerchunk للغة APL

مكتبة kerchunk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kerchunk`.

## التثبيت

```
عمار مكتبة تحميل kerchunk
```

أو من داخل مشروعك:

```apl
استورد kerchunk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kerchunk`، فلازم تكون متسطبة:

```
pip install kerchunk
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 81، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيرتشونك_تيف_تيف_إلى_زار` | `kerchunk.tiff.tiff_to_zarr` | دالة |
| `كيرتشونك_تيف_جينيرات_كوردس` | `kerchunk.tiff.generate_coords` | دالة |
| `كيرتشونك_دف_جلب_فاريابليس` | `kerchunk.df.get_variables` | دالة |
| `كيرتشونك_دف_ريفس_إلى_داتافرام` | `kerchunk.df.refs_to_dataframe` | دالة |
| `كيرتشونك_زار_سينجل_زار` | `kerchunk.zarr.single_zarr` | دالة |
| `كيرتشونك_ضبط_ريفيرينك_فيليسيستيم_كاتشابل` | `kerchunk.set_reference_filesystem_cachable` | دالة |
| `كيرتشونك_كساري_باكيند_افتح_ريفيرينك_داتاسيت` | `kerchunk.xarray_backend.open_reference_dataset` | دالة |
| `كيرتشونك_كساري_باكيند_كيرتشونك_باكيند` | `kerchunk.xarray_backend.KerchunkBackend` | دالة |
| `كيرتشونك_كساري_باكيند_كيرتشونك_باكيند_افتح_داتاسيت` | `kerchunk.xarray_backend.KerchunkBackend.open_dataset` | دالة |
| `كيرتشونك_كساري_باكيند_كيرتشونك_باكيند_جويس_كان_افتح` | `kerchunk.xarray_backend.KerchunkBackend.guess_can_open` | دالة |
| `كيرتشونك_كوديكس_GRIB_زار_كوديك` | `kerchunk.codecs.GRIBZarrCodec` | دالة |
| `كيرتشونك_كوديكس_GRIB_زار_كوديك_إلى_قاموس` | `kerchunk.codecs.GRIBZarrCodec.to_dict` | دالة |
| `كيرتشونك_كوديكس_GRIB_زار_كوديك_فروم_قاموس` | `kerchunk.codecs.GRIBZarrCodec.from_dict` | دالة |
| `كيرتشونك_كوديكس_GRIB_زار_كوديك_كومبوت_ينكوديد_حجم` | `kerchunk.codecs.GRIBZarrCodec.compute_encoded_size` | دالة |
| `كيرتشونك_كوديكس_GRIB_كوديك` | `kerchunk.codecs.GRIBCodec` | دالة |
| `كيرتشونك_كوديكس_GRIB_كوديك_ديكود` | `kerchunk.codecs.GRIBCodec.decode` | دالة |
| `كيرتشونك_كوديكس_GRIB_كوديك_ينكود` | `kerchunk.codecs.GRIBCodec.encode` | دالة |
| `كيرتشونك_كوديكس_اسي_تابل_كوديك` | `kerchunk.codecs.AsciiTableCodec` | دالة |
| `كيرتشونك_كوديكس_اسي_تابل_كوديك_ديكود` | `kerchunk.codecs.AsciiTableCodec.decode` | دالة |
| `كيرتشونك_كوديكس_اسي_تابل_كوديك_ينكود` | `kerchunk.codecs.AsciiTableCodec.encode` | دالة |
| `كيرتشونك_كوديكس_ديفلات_كوديك` | `kerchunk.codecs.DeflateCodec` | دالة |
| `كيرتشونك_كوديكس_ديفلات_كوديك_ديكود` | `kerchunk.codecs.DeflateCodec.decode` | دالة |
| `كيرتشونك_كوديكس_ديفلات_كوديك_ينكود` | `kerchunk.codecs.DeflateCodec.encode` | دالة |
| `كيرتشونك_كوديكس_ريكورد_اري_ميمبير` | `kerchunk.codecs.RecordArrayMember` | دالة |
| `كيرتشونك_كوديكس_ريكورد_اري_ميمبير_ديكود` | `kerchunk.codecs.RecordArrayMember.decode` | دالة |
| `كيرتشونك_كوديكس_ريكورد_اري_ميمبير_ينكود` | `kerchunk.codecs.RecordArrayMember.encode` | دالة |
| `كيرتشونك_كوديكس_زليب_كوديك` | `kerchunk.codecs.ZlibCodec` | دالة |
| `كيرتشونك_كوديكس_زليب_كوديك_ديكود` | `kerchunk.codecs.ZlibCodec.decode` | دالة |
| `كيرتشونك_كوديكس_زليب_كوديك_ينكود` | `kerchunk.codecs.ZlibCodec.encode` | دالة |
| `كيرتشونك_كوديكس_فار_ار_كوديك` | `kerchunk.codecs.VarArrCodec` | دالة |
| `كيرتشونك_كوديكس_فار_ار_كوديك_ديكود` | `kerchunk.codecs.VarArrCodec.decode` | دالة |
| `كيرتشونك_كوديكس_فار_ار_كوديك_ينكود` | `kerchunk.codecs.VarArrCodec.encode` | دالة |
| `كيرتشونك_كوديكس_فيل_سترينجس_كوديك` | `kerchunk.codecs.FillStringsCodec` | دالة |
| `كيرتشونك_كوديكس_فيل_سترينجس_كوديك_ديكود` | `kerchunk.codecs.FillStringsCodec.decode` | دالة |
| `كيرتشونك_كوديكس_فيل_سترينجس_كوديك_ينكود` | `kerchunk.codecs.FillStringsCodec.encode` | دالة |
| `كيرتشونك_كومبين_أسقط` | `kerchunk.combine.drop` | دالة |
| `كيرتشونك_كومبين_اوتو_داسك` | `kerchunk.combine.auto_dask` | دالة |
| `كيرتشونك_كومبين_جوست_حمّل` | `kerchunk.combine.JustLoad` | دالة |
| `كيرتشونك_كومبين_جوست_حمّل_ترانسلات` | `kerchunk.combine.JustLoad.translate` | دالة |
| `كيرتشونك_كومبين_كونكاتينات_اريس` | `kerchunk.combine.concatenate_arrays` | دالة |
| `كيرتشونك_كومبين_مولتي_زار_إلى_زار` | `kerchunk.combine.MultiZarrToZarr` | دالة |
| `كيرتشونك_كومبين_مولتي_زار_إلى_زار_ألحق` | `kerchunk.combine.MultiZarrToZarr.append` | دالة |
| `كيرتشونك_كومبين_مولتي_زار_إلى_زار_أول_باس` | `kerchunk.combine.MultiZarrToZarr.first_pass` | دالة |
| `كيرتشونك_كومبين_مولتي_زار_إلى_زار_ترانسلات` | `kerchunk.combine.MultiZarrToZarr.translate` | دالة |
| `كيرتشونك_كومبين_مولتي_زار_إلى_زار_ثانية_باس` | `kerchunk.combine.MultiZarrToZarr.second_pass` | دالة |
| `كيرتشونك_كومبين_مولتي_زار_إلى_زار_ستور_كوردس` | `kerchunk.combine.MultiZarrToZarr.store_coords` | دالة |
| `كيرتشونك_كومبين_ميرج_فارس` | `kerchunk.combine.merge_vars` | دالة |
| `كيرتشونك_مز_ML_أساس_64_كوديك` | `kerchunk.mzML.Base64Codec` | دالة |
| `كيرتشونك_مز_ML_أساس_64_كوديك_ديكود` | `kerchunk.mzML.Base64Codec.decode` | دالة |
| `كيرتشونك_مز_ML_أساس_64_كوديك_ينكود` | `kerchunk.mzML.Base64Codec.encode` | دالة |
| `كيرتشونك_مز_ML_اقرأ_تاج` | `kerchunk.mzML.read_tag` | دالة |
| `كيرتشونك_مز_ML_ريدونتيل` | `kerchunk.mzML.readuntil` | دالة |
| `كيرتشونك_نيت_CDF_3_نيت_CDF_3_إلى_زار` | `kerchunk.netCDF3.NetCDF3ToZarr` | دالة |
| `كيرتشونك_نيت_CDF_3_نيت_CDF_3_إلى_زار_ترانسلات` | `kerchunk.netCDF3.NetCDF3ToZarr.translate` | دالة |
| `كيرتشونك_هدف_4_HDF_4_إلى_زار` | `kerchunk.hdf4.HDF4ToZarr` | دالة |
| `كيرتشونك_هدف_4_HDF_4_إلى_زار_اقرأ_د` | `kerchunk.hdf4.HDF4ToZarr.read_dd` | دالة |
| `كيرتشونك_هدف_4_HDF_4_إلى_زار_اقرأ_ده` | `kerchunk.hdf4.HDF4ToZarr.read_ddh` | دالة |
| `كيرتشونك_هدف_4_HDF_4_إلى_زار_اقرأ_صحيح` | `kerchunk.hdf4.HDF4ToZarr.read_int` | دالة |
| `كيرتشونك_هدف_4_HDF_4_إلى_زار_ترانسلات` | `kerchunk.hdf4.HDF4ToZarr.translate` | دالة |
| `كيرتشونك_هدف_4_HDF_4_إلى_زار_ديكود` | `kerchunk.hdf4.HDF4ToZarr.decode` | دالة |
| `كيرتشونك_هدف_4_ريج` | `kerchunk.hdf4.reg` | دالة |
| `كيرتشونك_هدف_سينجل_هدف_5_إلى_زار` | `kerchunk.hdf.SingleHdf5ToZarr` | دالة |
| `كيرتشونك_هدف_سينجل_هدف_5_إلى_زار_أغلق` | `kerchunk.hdf.SingleHdf5ToZarr.close` | دالة |
| `كيرتشونك_هدف_سينجل_هدف_5_إلى_زار_ترانسلات` | `kerchunk.hdf.SingleHdf5ToZarr.translate` | دالة |
| `كيرتشونك_هدف_هدف_5_فيتور_نوت_سوبورتيد` | `kerchunk.hdf.Hdf5FeatureNotSupported` | دالة |
| `كيرتشونك_هدف_يملك_فيسيتيتيمس_لينكس` | `kerchunk.hdf.has_visititems_links` | دالة |
| `كيرتشونك_وتيلس_ترانسلات_ريفس_سيرياليزابل` | `kerchunk.utils.translate_refs_serializable` | دالة |
| `كيرتشونك_وتيلس_تيمبلاتيز` | `kerchunk.utils.templateize` | دالة |
| `كيرتشونك_وتيلس_دو_ينلين` | `kerchunk.utils.do_inline` | دالة |
| `كيرتشونك_وتيلس_ديريفيرينك_ارتشيفيس` | `kerchunk.utils.dereference_archives` | دالة |
| `كيرتشونك_وتيلس_ريفس_اس_ستور` | `kerchunk.utils.refs_as_store` | دالة |
| `كيرتشونك_وتيلس_ريفس_اس_فس` | `kerchunk.utils.refs_as_fs` | دالة |
| `كيرتشونك_وتيلس_رينام_تارجيت` | `kerchunk.utils.rename_target` | دالة |
| `كيرتشونك_وتيلس_رينام_تارجيت_فيليس` | `kerchunk.utils.rename_target_files` | دالة |
| `كيرتشونك_وتيلس_سوبتشونك` | `kerchunk.utils.subchunk` | دالة |
| `كيرتشونك_وتيلس_فس_اس_ستور` | `kerchunk.utils.fs_as_store` | دالة |
| `كيرتشونك_وتيلس_قاموس_إلى_ستور` | `kerchunk.utils.dict_to_store` | دالة |
| `كيرتشونك_وتيلس_كلاس_فاكتوري` | `kerchunk.utils.class_factory` | دالة |
| `كيرتشونك_وتيلس_كونسوليدات` | `kerchunk.utils.consolidate` | دالة |
| `كيرتشونك_وتيلس_ينكود_فيل_قيمة` | `kerchunk.utils.encode_fill_value` | دالة |
| `كيرتشونك_وتيلس_ينلين_اري` | `kerchunk.utils.inline_array` | دالة |
| `كيرتشونك_نيت_CDF_3_NC_فاريابل` | `kerchunk.netCDF3.NC_VARIABLE` | ثابت |
| `كيرتشونك_نيت_CDF_3_ZERO` | `kerchunk.netCDF3.ZERO` | ثابت |
