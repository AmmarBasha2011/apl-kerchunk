"""مولّد تلقائياً — مكتبة kerchunk لـ APL.

مكتبة kerchunk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kerchunk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KERCHUNK_FUNCS = {
    "كيرتشونك_تيف_تيف_إلى_زار": "kerchunk.tiff.tiff_to_zarr",
    "كيرتشونك_تيف_جينيرات_كوردس": "kerchunk.tiff.generate_coords",
    "كيرتشونك_دف_جلب_فاريابليس": "kerchunk.df.get_variables",
    "كيرتشونك_دف_ريفس_إلى_داتافرام": "kerchunk.df.refs_to_dataframe",
    "كيرتشونك_زار_سينجل_زار": "kerchunk.zarr.single_zarr",
    "كيرتشونك_ضبط_ريفيرينك_فيليسيستيم_كاتشابل": "kerchunk.set_reference_filesystem_cachable",
    "كيرتشونك_كساري_باكيند_افتح_ريفيرينك_داتاسيت": "kerchunk.xarray_backend.open_reference_dataset",
    "كيرتشونك_كساري_باكيند_كيرتشونك_باكيند": "kerchunk.xarray_backend.KerchunkBackend",
    "كيرتشونك_كساري_باكيند_كيرتشونك_باكيند_افتح_داتاسيت": "kerchunk.xarray_backend.KerchunkBackend.open_dataset",
    "كيرتشونك_كساري_باكيند_كيرتشونك_باكيند_جويس_كان_افتح": "kerchunk.xarray_backend.KerchunkBackend.guess_can_open",
    "كيرتشونك_كوديكس_GRIB_زار_كوديك": "kerchunk.codecs.GRIBZarrCodec",
    "كيرتشونك_كوديكس_GRIB_زار_كوديك_إلى_قاموس": "kerchunk.codecs.GRIBZarrCodec.to_dict",
    "كيرتشونك_كوديكس_GRIB_زار_كوديك_فروم_قاموس": "kerchunk.codecs.GRIBZarrCodec.from_dict",
    "كيرتشونك_كوديكس_GRIB_زار_كوديك_كومبوت_ينكوديد_حجم": "kerchunk.codecs.GRIBZarrCodec.compute_encoded_size",
    "كيرتشونك_كوديكس_GRIB_كوديك": "kerchunk.codecs.GRIBCodec",
    "كيرتشونك_كوديكس_GRIB_كوديك_ديكود": "kerchunk.codecs.GRIBCodec.decode",
    "كيرتشونك_كوديكس_GRIB_كوديك_ينكود": "kerchunk.codecs.GRIBCodec.encode",
    "كيرتشونك_كوديكس_اسي_تابل_كوديك": "kerchunk.codecs.AsciiTableCodec",
    "كيرتشونك_كوديكس_اسي_تابل_كوديك_ديكود": "kerchunk.codecs.AsciiTableCodec.decode",
    "كيرتشونك_كوديكس_اسي_تابل_كوديك_ينكود": "kerchunk.codecs.AsciiTableCodec.encode",
    "كيرتشونك_كوديكس_ديفلات_كوديك": "kerchunk.codecs.DeflateCodec",
    "كيرتشونك_كوديكس_ديفلات_كوديك_ديكود": "kerchunk.codecs.DeflateCodec.decode",
    "كيرتشونك_كوديكس_ديفلات_كوديك_ينكود": "kerchunk.codecs.DeflateCodec.encode",
    "كيرتشونك_كوديكس_ريكورد_اري_ميمبير": "kerchunk.codecs.RecordArrayMember",
    "كيرتشونك_كوديكس_ريكورد_اري_ميمبير_ديكود": "kerchunk.codecs.RecordArrayMember.decode",
    "كيرتشونك_كوديكس_ريكورد_اري_ميمبير_ينكود": "kerchunk.codecs.RecordArrayMember.encode",
    "كيرتشونك_كوديكس_زليب_كوديك": "kerchunk.codecs.ZlibCodec",
    "كيرتشونك_كوديكس_زليب_كوديك_ديكود": "kerchunk.codecs.ZlibCodec.decode",
    "كيرتشونك_كوديكس_زليب_كوديك_ينكود": "kerchunk.codecs.ZlibCodec.encode",
    "كيرتشونك_كوديكس_فار_ار_كوديك": "kerchunk.codecs.VarArrCodec",
    "كيرتشونك_كوديكس_فار_ار_كوديك_ديكود": "kerchunk.codecs.VarArrCodec.decode",
    "كيرتشونك_كوديكس_فار_ار_كوديك_ينكود": "kerchunk.codecs.VarArrCodec.encode",
    "كيرتشونك_كوديكس_فيل_سترينجس_كوديك": "kerchunk.codecs.FillStringsCodec",
    "كيرتشونك_كوديكس_فيل_سترينجس_كوديك_ديكود": "kerchunk.codecs.FillStringsCodec.decode",
    "كيرتشونك_كوديكس_فيل_سترينجس_كوديك_ينكود": "kerchunk.codecs.FillStringsCodec.encode",
    "كيرتشونك_كومبين_أسقط": "kerchunk.combine.drop",
    "كيرتشونك_كومبين_اوتو_داسك": "kerchunk.combine.auto_dask",
    "كيرتشونك_كومبين_جوست_حمّل": "kerchunk.combine.JustLoad",
    "كيرتشونك_كومبين_جوست_حمّل_ترانسلات": "kerchunk.combine.JustLoad.translate",
    "كيرتشونك_كومبين_كونكاتينات_اريس": "kerchunk.combine.concatenate_arrays",
    "كيرتشونك_كومبين_مولتي_زار_إلى_زار": "kerchunk.combine.MultiZarrToZarr",
    "كيرتشونك_كومبين_مولتي_زار_إلى_زار_ألحق": "kerchunk.combine.MultiZarrToZarr.append",
    "كيرتشونك_كومبين_مولتي_زار_إلى_زار_أول_باس": "kerchunk.combine.MultiZarrToZarr.first_pass",
    "كيرتشونك_كومبين_مولتي_زار_إلى_زار_ترانسلات": "kerchunk.combine.MultiZarrToZarr.translate",
    "كيرتشونك_كومبين_مولتي_زار_إلى_زار_ثانية_باس": "kerchunk.combine.MultiZarrToZarr.second_pass",
    "كيرتشونك_كومبين_مولتي_زار_إلى_زار_ستور_كوردس": "kerchunk.combine.MultiZarrToZarr.store_coords",
    "كيرتشونك_كومبين_ميرج_فارس": "kerchunk.combine.merge_vars",
    "كيرتشونك_مز_ML_أساس_64_كوديك": "kerchunk.mzML.Base64Codec",
    "كيرتشونك_مز_ML_أساس_64_كوديك_ديكود": "kerchunk.mzML.Base64Codec.decode",
    "كيرتشونك_مز_ML_أساس_64_كوديك_ينكود": "kerchunk.mzML.Base64Codec.encode",
    "كيرتشونك_مز_ML_اقرأ_تاج": "kerchunk.mzML.read_tag",
    "كيرتشونك_مز_ML_ريدونتيل": "kerchunk.mzML.readuntil",
    "كيرتشونك_نيت_CDF_3_نيت_CDF_3_إلى_زار": "kerchunk.netCDF3.NetCDF3ToZarr",
    "كيرتشونك_نيت_CDF_3_نيت_CDF_3_إلى_زار_ترانسلات": "kerchunk.netCDF3.NetCDF3ToZarr.translate",
    "كيرتشونك_هدف_4_HDF_4_إلى_زار": "kerchunk.hdf4.HDF4ToZarr",
    "كيرتشونك_هدف_4_HDF_4_إلى_زار_اقرأ_د": "kerchunk.hdf4.HDF4ToZarr.read_dd",
    "كيرتشونك_هدف_4_HDF_4_إلى_زار_اقرأ_ده": "kerchunk.hdf4.HDF4ToZarr.read_ddh",
    "كيرتشونك_هدف_4_HDF_4_إلى_زار_اقرأ_صحيح": "kerchunk.hdf4.HDF4ToZarr.read_int",
    "كيرتشونك_هدف_4_HDF_4_إلى_زار_ترانسلات": "kerchunk.hdf4.HDF4ToZarr.translate",
    "كيرتشونك_هدف_4_HDF_4_إلى_زار_ديكود": "kerchunk.hdf4.HDF4ToZarr.decode",
    "كيرتشونك_هدف_4_ريج": "kerchunk.hdf4.reg",
    "كيرتشونك_هدف_سينجل_هدف_5_إلى_زار": "kerchunk.hdf.SingleHdf5ToZarr",
    "كيرتشونك_هدف_سينجل_هدف_5_إلى_زار_أغلق": "kerchunk.hdf.SingleHdf5ToZarr.close",
    "كيرتشونك_هدف_سينجل_هدف_5_إلى_زار_ترانسلات": "kerchunk.hdf.SingleHdf5ToZarr.translate",
    "كيرتشونك_هدف_هدف_5_فيتور_نوت_سوبورتيد": "kerchunk.hdf.Hdf5FeatureNotSupported",
    "كيرتشونك_هدف_يملك_فيسيتيتيمس_لينكس": "kerchunk.hdf.has_visititems_links",
    "كيرتشونك_وتيلس_ترانسلات_ريفس_سيرياليزابل": "kerchunk.utils.translate_refs_serializable",
    "كيرتشونك_وتيلس_تيمبلاتيز": "kerchunk.utils.templateize",
    "كيرتشونك_وتيلس_دو_ينلين": "kerchunk.utils.do_inline",
    "كيرتشونك_وتيلس_ديريفيرينك_ارتشيفيس": "kerchunk.utils.dereference_archives",
    "كيرتشونك_وتيلس_ريفس_اس_ستور": "kerchunk.utils.refs_as_store",
    "كيرتشونك_وتيلس_ريفس_اس_فس": "kerchunk.utils.refs_as_fs",
    "كيرتشونك_وتيلس_رينام_تارجيت": "kerchunk.utils.rename_target",
    "كيرتشونك_وتيلس_رينام_تارجيت_فيليس": "kerchunk.utils.rename_target_files",
    "كيرتشونك_وتيلس_سوبتشونك": "kerchunk.utils.subchunk",
    "كيرتشونك_وتيلس_فس_اس_ستور": "kerchunk.utils.fs_as_store",
    "كيرتشونك_وتيلس_قاموس_إلى_ستور": "kerchunk.utils.dict_to_store",
    "كيرتشونك_وتيلس_كلاس_فاكتوري": "kerchunk.utils.class_factory",
    "كيرتشونك_وتيلس_كونسوليدات": "kerchunk.utils.consolidate",
    "كيرتشونك_وتيلس_ينكود_فيل_قيمة": "kerchunk.utils.encode_fill_value",
    "كيرتشونك_وتيلس_ينلين_اري": "kerchunk.utils.inline_array",
}

KERCHUNK_CONSTS = {
    "كيرتشونك_نيت_CDF_3_NC_فاريابل": "kerchunk.netCDF3.NC_VARIABLE",
    "كيرتشونك_نيت_CDF_3_ZERO": "kerchunk.netCDF3.ZERO",
}

IMPORT_MODULES = ['kerchunk', 'kerchunk.codecs', 'kerchunk.combine', 'kerchunk.df', 'kerchunk.hdf', 'kerchunk.hdf4', 'kerchunk.mzML', 'kerchunk.netCDF3', 'kerchunk.tiff', 'kerchunk.utils', 'kerchunk.xarray_backend', 'kerchunk.zarr']
IMPORT_CHECK = r"(?<![\w.])(?:kerchunk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KERCHUNK_HELP = [
    "# kerchunk - مكتبة kerchunk للغة APL",
]

_KERCHUNK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kerchunk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KERCHUNK_CONSTS:
        return KERCHUNK_CONSTS[word]
    if word in KERCHUNK_FUNCS:
        return KERCHUNK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KERCHUNK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KERCHUNK_TOKEN.sub(_kerchunk_replace, text)
