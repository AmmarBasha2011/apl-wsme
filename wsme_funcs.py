"""مولّد تلقائياً — مكتبة wsme لـ APL.

مكتبة wsme للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wsme، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WSME_FUNCS = {
    "وسم_أنواع_I_بف_4_ادريس_نوع": "wsme.types.IPv4AddressType",
    "وسم_أنواع_I_بف_4_ادريس_نوع_فاليدات": "wsme.types.IPv4AddressType.validate",
    "وسم_أنواع_I_بف_6_ادريس_نوع": "wsme.types.IPv6AddressType",
    "وسم_أنواع_I_بف_6_ادريس_نوع_فاليدات": "wsme.types.IPv6AddressType.validate",
    "وسم_أنواع_أساس": "wsme.types.Base",
    "وسم_أنواع_أساس_ميتا": "wsme.types.BaseMeta",
    "وسم_أنواع_اري_نوع": "wsme.types.ArrayType",
    "وسم_أنواع_اري_نوع_عينة": "wsme.types.ArrayType.sample",
    "وسم_أنواع_اري_نوع_فاليدات": "wsme.types.ArrayType.validate",
    "وسم_أنواع_بيناري_نوع": "wsme.types.BinaryType",
    "وسم_أنواع_بيناري_نوع_توباسيتيب": "wsme.types.BinaryType.tobasetype",
    "وسم_أنواع_بيناري_نوع_فرومباسيتيب": "wsme.types.BinaryType.frombasetype",
    "وسم_أنواع_ديناميك_أساس": "wsme.types.DynamicBase",
    "وسم_أنواع_ديناميك_أساس_أضف_اتريبوتيس": "wsme.types.DynamicBase.add_attributes",
    "وسم_أنواع_رتّب_اتريبوتيس": "wsme.types.sort_attributes",
    "وسم_أنواع_ريجيستري": "wsme.types.Registry",
    "وسم_أنواع_ريجيستري_ريجيستير": "wsme.types.Registry.register",
    "وسم_أنواع_ريجيستري_ريريجيستير": "wsme.types.Registry.reregister",
    "وسم_أنواع_ريجيستري_ريسولف_نوع": "wsme.types.Registry.resolve_type",
    "وسم_أنواع_ريجيستري_لوكوب": "wsme.types.Registry.lookup",
    "وسم_أنواع_ريجيستير_نوع": "wsme.types.register_type",
    "وسم_أنواع_فاليدات_قيمة": "wsme.types.validate_value",
    "وسم_أنواع_قائمة_اتريبوتيس": "wsme.types.list_attributes",
    "وسم_أنواع_قاموس_نوع": "wsme.types.DictType",
    "وسم_أنواع_قاموس_نوع_عينة": "wsme.types.DictType.sample",
    "وسم_أنواع_قاموس_نوع_فاليدات": "wsme.types.DictType.validate",
    "وسم_أنواع_ماك_داتاهولدير": "wsme.types.make_dataholder",
    "وسم_أنواع_ملف": "wsme.types.File",
    "وسم_أنواع_نص_نوع": "wsme.types.StringType",
    "وسم_أنواع_نص_نوع_فاليدات": "wsme.types.StringType.validate",
    "وسم_أنواع_وساتر": "wsme.types.wsattr",
    "وسم_أنواع_وسبروبيرتي": "wsme.types.wsproperty",
    "وسم_أنواع_وسير_نوع": "wsme.types.UserType",
    "وسم_أنواع_وسير_نوع_توباسيتيب": "wsme.types.UserType.tobasetype",
    "وسم_أنواع_وسير_نوع_فاليدات": "wsme.types.UserType.validate",
    "وسم_أنواع_وسير_نوع_فرومباسيتيب": "wsme.types.UserType.frombasetype",
    "وسم_أنواع_ونسيت_نوع": "wsme.types.UnsetType",
    "وسم_أنواع_ويد_نوع": "wsme.types.UuidType",
    "وسم_أنواع_ويد_نوع_فاليدات": "wsme.types.UuidType.validate",
    "وسم_أنواع_يساري": "wsme.types.isarray",
    "وسم_أنواع_يسديكت": "wsme.types.isdict",
    "وسم_أنواع_يسكومبليكس": "wsme.types.iscomplex",
    "وسم_أنواع_يسوساتر": "wsme.types.iswsattr",
    "وسم_أنواع_يسوسيرتيب": "wsme.types.isusertype",
    "وسم_أنواع_ينتيجير_نوع": "wsme.types.IntegerType",
    "وسم_أنواع_ينتيجير_نوع_فاليدات": "wsme.types.IntegerType.validate",
    "وسم_أنواع_ينتيجير_نوع_فرومباسيتيب": "wsme.types.IntegerType.frombasetype",
    "وسم_أنواع_ينسبيكت_كلاس": "wsme.types.inspect_class",
    "وسم_أنواع_ينوم": "wsme.types.Enum",
    "وسم_أنواع_ينوم_توباسيتيب": "wsme.types.Enum.tobasetype",
    "وسم_أنواع_ينوم_فاليدات": "wsme.types.Enum.validate",
    "وسم_أنواع_ينوم_فرومباسيتيب": "wsme.types.Enum.frombasetype",
    "وسم_ابي_جيتارجسبيك": "wsme.api.getargspec",
    "وسم_ابي_ريسبونس": "wsme.api.Response",
    "وسم_ابي_سيجناتور": "wsme.api.signature",
    "وسم_ابي_فورمات_استثناء": "wsme.api.format_exception",
    "وسم_ابي_فونكتيون_ارجومينت": "wsme.api.FunctionArgument",
    "وسم_ابي_فونكتيون_ارجومينت_ريسولف_نوع": "wsme.api.FunctionArgument.resolve_type",
    "وسم_ابي_فونكتيون_ديفينيتيون": "wsme.api.FunctionDefinition",
    "وسم_ابي_فونكتيون_ديفينيتيون_جلب": "wsme.api.FunctionDefinition.get",
    "وسم_ابي_فونكتيون_ديفينيتيون_جلب_ارج": "wsme.api.FunctionDefinition.get_arg",
    "وسم_ابي_فونكتيون_ديفينيتيون_ريسولف_أنواع": "wsme.api.FunctionDefinition.resolve_types",
    "وسم_ابي_فونكتيون_ديفينيتيون_ضبط_ارج_أنواع": "wsme.api.FunctionDefinition.set_arg_types",
    "وسم_ابي_فونكتيون_ديفينيتيون_ضبط_خيارات": "wsme.api.FunctionDefinition.set_options",
    "وسم_ابي_ورابفونك": "wsme.api.wrapfunc",
    "وسم_ابي_يسوسميفونكتيون": "wsme.api.iswsmefunction",
    "وسم_بروتوكول_استدعاء_كونتيكست": "wsme.protocol.CallContext",
    "وسم_بروتوكول_بروتوكول": "wsme.protocol.Protocol",
    "وسم_بروتوكول_بروتوكول_اقرأ_ارجومينتس": "wsme.protocol.Protocol.read_arguments",
    "وسم_بروتوكول_بروتوكول_اكسيبت": "wsme.protocol.Protocol.accept",
    "وسم_بروتوكول_بروتوكول_تكرار_راوتيس": "wsme.protocol.Protocol.iter_routes",
    "وسم_بروتوكول_بروتوكول_تكرار_كالس": "wsme.protocol.Protocol.iter_calls",
    "وسم_بروتوكول_بروتوكول_ريسولف_مسار": "wsme.protocol.Protocol.resolve_path",
    "وسم_بروتوكول_بروتوكول_يكستراكت_مسار": "wsme.protocol.Protocol.extract_path",
    "وسم_بروتوكول_بروتوكول_ينكود_عينة_بارامس": "wsme.protocol.Protocol.encode_sample_params",
    "وسم_بروتوكول_بروتوكول_ينكود_عينة_قيمة": "wsme.protocol.Protocol.encode_sample_value",
    "وسم_بروتوكول_بروتوكول_ينكود_عينة_نتيجة": "wsme.protocol.Protocol.encode_sample_result",
    "وسم_بروتوكول_بروتوكول_ينكود_نتيجة": "wsme.protocol.Protocol.encode_result",
    "وسم_بروتوكول_جيتبروتوكول": "wsme.protocol.getprotocol",
    "وسم_بروتوكول_ريجيستير_بروتوكول": "wsme.protocol.register_protocol",
    "وسم_بروتوكول_ميديا_نوع_اكسيبت": "wsme.protocol.media_type_accept",
    "وسم_بروتوكول_وبجيكت_قاموس": "wsme.protocol.ObjectDict",
    "وسم_بروتوكول_يكسبوس": "wsme.protocol.expose",
    "وسم_روت_WS_روت": "wsme.root.WSRoot",
    "وسم_روت_WS_روت_ادبروتوكول": "wsme.root.WSRoot.addprotocol",
    "وسم_روت_WS_روت_بداية": "wsme.root.WSRoot.begin",
    "وسم_روت_WS_روت_جد_راوت": "wsme.root.WSRoot.find_route",
    "وسم_روت_WS_روت_جيتابي": "wsme.root.WSRoot.getapi",
    "وسم_روت_WS_روت_وسجياب": "wsme.root.WSRoot.wsgiapp",
    "وسم_روت_افتراضي_بريبار_ريسبونس_بودي": "wsme.root.default_prepare_response_body",
    "وسم_روت_دومي_ترانساكتيون": "wsme.root.DummyTransaction",
    "وسم_روت_دومي_ترانساكتيون_ابورت": "wsme.root.DummyTransaction.abort",
    "وسم_روت_دومي_ترانساكتيون_كوميت": "wsme.root.DummyTransaction.commit",
    "وسم_رونتيم_تشيك_ارجومينتس": "wsme.runtime.check_arguments",
    "وسم_ريست_ارجس_ارجس_فروم_ارجس": "wsme.rest.args.args_from_args",
    "وسم_ريست_ارجس_ارجس_فروم_بارامس": "wsme.rest.args.args_from_params",
    "وسم_ريست_ارجس_ارجس_فروم_بودي": "wsme.rest.args.args_from_body",
    "وسم_ريست_ارجس_اري_فروم_بارام": "wsme.rest.args.array_from_param",
    "وسم_ريست_ارجس_اري_فروم_بارامس": "wsme.rest.args.array_from_params",
    "وسم_ريست_ارجس_تاريخ_فروم_بارام": "wsme.rest.args.date_from_param",
    "وسم_ريست_ارجس_تاريخ_ووقت_فروم_بارام": "wsme.rest.args.datetime_from_param",
    "وسم_ريست_ارجس_جلب_ارجس": "wsme.rest.args.get_args",
    "وسم_ريست_ارجس_فيليتيب_فروم_بارام": "wsme.rest.args.filetype_from_param",
    "وسم_ريست_ارجس_قاموس_فروم_بارامس": "wsme.rest.args.dict_from_params",
    "وسم_ريست_ارجس_كومبين_ارجس": "wsme.rest.args.combine_args",
    "وسم_ريست_ارجس_وسيرتيب_فروم_بارام": "wsme.rest.args.usertype_from_param",
    "وسم_ريست_ارجس_وسيرتيب_فروم_بارامس": "wsme.rest.args.usertype_from_params",
    "وسم_ريست_ارجس_وقت_فروم_بارام": "wsme.rest.args.time_from_param",
    "وسم_ريست_بروتوكول_ريست_بروتوكول": "wsme.rest.protocol.RestProtocol",
    "وسم_ريست_بروتوكول_ريست_بروتوكول_اقرأ_ارجومينتس": "wsme.rest.protocol.RestProtocol.read_arguments",
    "وسم_ريست_بروتوكول_ريست_بروتوكول_اكسيبت": "wsme.rest.protocol.RestProtocol.accept",
    "وسم_ريست_بروتوكول_ريست_بروتوكول_تكرار_كالس": "wsme.rest.protocol.RestProtocol.iter_calls",
    "وسم_ريست_بروتوكول_ريست_بروتوكول_يكستراكت_مسار": "wsme.rest.protocol.RestProtocol.extract_path",
    "وسم_ريست_بروتوكول_ريست_بروتوكول_ينكود_خطأ": "wsme.rest.protocol.RestProtocol.encode_error",
    "وسم_ريست_بروتوكول_ريست_بروتوكول_ينكود_نتيجة": "wsme.rest.protocol.RestProtocol.encode_result",
    "وسم_ريست_جسون_اري_توجسون": "wsme.rest.json.array_tojson",
    "وسم_ريست_جسون_اري_فرومجسون": "wsme.rest.json.array_fromjson",
    "وسم_ريست_جسون_بارس": "wsme.rest.json.parse",
    "وسم_ريست_جسون_بايتات_توجسون": "wsme.rest.json.bytes_tojson",
    "وسم_ريست_جسون_تاريخ_توجسون": "wsme.rest.json.date_tojson",
    "وسم_ريست_جسون_تاريخ_فرومجسون": "wsme.rest.json.date_fromjson",
    "وسم_ريست_جسون_تاريخ_ووقت_توجسون": "wsme.rest.json.datetime_tojson",
    "وسم_ريست_جسون_تاريخ_ووقت_فرومجسون": "wsme.rest.json.datetime_fromjson",
    "وسم_ريست_جسون_ديسيمال_توجسون": "wsme.rest.json.decimal_tojson",
    "وسم_ريست_جسون_ديسيمال_فرومجسون": "wsme.rest.json.decimal_fromjson",
    "وسم_ريست_جسون_قاموس_توجسون": "wsme.rest.json.dict_tojson",
    "وسم_ريست_جسون_قاموس_فرومجسون": "wsme.rest.json.dict_fromjson",
    "وسم_ريست_جسون_منطقي_فرومجسون": "wsme.rest.json.bool_fromjson",
    "وسم_ريست_جسون_نص_فرومجسون": "wsme.rest.json.str_fromjson",
    "وسم_ريست_جسون_نص_فرومجسون_2": "wsme.rest.json.text_fromjson",
    "وسم_ريست_جسون_نوميريك_فرومجسون": "wsme.rest.json.numeric_fromjson",
    "وسم_ريست_جسون_وقت_توجسون": "wsme.rest.json.time_tojson",
    "وسم_ريست_جسون_وقت_فرومجسون": "wsme.rest.json.time_fromjson",
    "وسم_ريست_جسون_ينكود_خطأ": "wsme.rest.json.encode_error",
    "وسم_ريست_جسون_ينكود_عينة_بارامس": "wsme.rest.json.encode_sample_params",
    "وسم_ريست_جسون_ينكود_عينة_قيمة": "wsme.rest.json.encode_sample_value",
    "وسم_ريست_جسون_ينكود_عينة_نتيجة": "wsme.rest.json.encode_sample_result",
    "وسم_ريست_جسون_ينكود_نتيجة": "wsme.rest.json.encode_result",
    "وسم_ريست_سكان_ابي": "wsme.rest.scan_api",
    "وسم_ريست_فاليدات": "wsme.rest.validate",
    "وسم_ريست_كسمل_اري_توكسمل": "wsme.rest.xml.array_toxml",
    "وسم_ريست_كسمل_اري_فرومكسمل": "wsme.rest.xml.array_fromxml",
    "وسم_ريست_كسمل_بارس": "wsme.rest.xml.parse",
    "وسم_ريست_كسمل_بايتات_توكسمل": "wsme.rest.xml.bytes_toxml",
    "وسم_ريست_كسمل_تاريخ_توكسمل": "wsme.rest.xml.date_toxml",
    "وسم_ريست_كسمل_تاريخ_فرومكسمل": "wsme.rest.xml.date_fromxml",
    "وسم_ريست_كسمل_تاريخ_ووقت_توكسمل": "wsme.rest.xml.datetime_toxml",
    "وسم_ريست_كسمل_تاريخ_ووقت_فرومكسمل": "wsme.rest.xml.datetime_fromxml",
    "وسم_ريست_كسمل_قاموس_توكسمل": "wsme.rest.xml.dict_toxml",
    "وسم_ريست_كسمل_قاموس_فرومكسمل": "wsme.rest.xml.dict_fromxml",
    "وسم_ريست_كسمل_كسمل_يندينت": "wsme.rest.xml.xml_indent",
    "وسم_ريست_كسمل_منطقي_توكسمل": "wsme.rest.xml.bool_toxml",
    "وسم_ريست_كسمل_منطقي_فرومكسمل": "wsme.rest.xml.bool_fromxml",
    "وسم_ريست_كسمل_وقت_فرومكسمل": "wsme.rest.xml.time_fromxml",
    "وسم_ريست_كسمل_ونيكود_فرومكسمل": "wsme.rest.xml.unicode_fromxml",
    "وسم_ريست_كسمل_ينكود_خطأ": "wsme.rest.xml.encode_error",
    "وسم_ريست_كسمل_ينكود_عينة_بارامس": "wsme.rest.xml.encode_sample_params",
    "وسم_ريست_كسمل_ينكود_عينة_قيمة": "wsme.rest.xml.encode_sample_value",
    "وسم_ريست_كسمل_ينكود_عينة_نتيجة": "wsme.rest.xml.encode_sample_result",
    "وسم_ريست_كسمل_ينكود_نتيجة": "wsme.rest.xml.encode_result",
    "وسم_ريست_يكسبوس": "wsme.rest.expose",
    "وسم_ريست_يكسبوس_احذف": "wsme.rest.expose.delete",
    "وسم_ريست_يكسبوس_بوت": "wsme.rest.expose.put",
    "وسم_ريست_يكسبوس_بوست": "wsme.rest.expose.post",
    "وسم_ريست_يكسبوس_جلب": "wsme.rest.expose.get",
    "وسم_ريست_يكسبوس_ويث_ميثود": "wsme.rest.expose.with_method",
    "وسم_وتيلس_بارس_يسوتيم": "wsme.utils.parse_isotime",
    "وسم_وتيلس_بارس_يسودات": "wsme.utils.parse_isodate",
    "وسم_وتيلس_بارس_يسوداتيتيم": "wsme.utils.parse_isodatetime",
    "وسم_وتيلس_هل_فاليد_كود": "wsme.utils.is_valid_code",
    "وسم_وتيلس_هل_كلينت_خطأ": "wsme.utils.is_client_error",
    "وسم_يكسك_كلينت_سيد_خطأ": "wsme.exc.ClientSideError",
    "وسم_يكسك_ميسينج_ارجومينت": "wsme.exc.MissingArgument",
    "وسم_يكسك_ونكنون_اتريبوت": "wsme.exc.UnknownAttribute",
    "وسم_يكسك_ونكنون_اتريبوت_أضف_فيلدنام": "wsme.exc.UnknownAttribute.add_fieldname",
    "وسم_يكسك_ونكنون_ارجومينت": "wsme.exc.UnknownArgument",
    "وسم_يكسك_ونكنون_فونكتيون": "wsme.exc.UnknownFunction",
    "وسم_يكسك_ينفاليد_ينبوت": "wsme.exc.InvalidInput",
}

WSME_CONSTS = {
    "وسم_ريست_ابيباث_ماكسلين": "wsme.rest.APIPATH_MAXLEN",
    "وسم_ريست_ارجس_ARRAY_MAX_SIZE": "wsme.rest.args.ARRAY_MAX_SIZE",
}

IMPORT_MODULES = ['wsme', 'wsme.api', 'wsme.exc', 'wsme.protocol', 'wsme.rest', 'wsme.rest.args', 'wsme.rest.json', 'wsme.rest.protocol', 'wsme.rest.xml', 'wsme.root', 'wsme.runtime', 'wsme.types', 'wsme.utils']
IMPORT_CHECK = r"(?<![\w.])(?:wsme)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WSME_HELP = [
    "# wsme - مكتبة wsme للغة APL",
]

_WSME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wsme_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WSME_CONSTS:
        return WSME_CONSTS[word]
    if word in WSME_FUNCS:
        return WSME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WSME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WSME_TOKEN.sub(_wsme_replace, text)
