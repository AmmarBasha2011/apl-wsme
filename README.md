# مكتبة wsme للغة APL

مكتبة wsme للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wsme`.

## التثبيت

```
عمار مكتبة تحميل wsme
```

أو من داخل مشروعك:

```apl
استورد wsme
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wsme`، فلازم تكون متسطبة:

```
pip install WSME
```

## الكلمات اللي بتضيفها

**180 عنصراً عربياً** (الدوال: 178، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسم_أنواع_I_بف_4_ادريس_نوع` | `wsme.types.IPv4AddressType` | دالة |
| `وسم_أنواع_I_بف_4_ادريس_نوع_فاليدات` | `wsme.types.IPv4AddressType.validate` | دالة |
| `وسم_أنواع_I_بف_6_ادريس_نوع` | `wsme.types.IPv6AddressType` | دالة |
| `وسم_أنواع_I_بف_6_ادريس_نوع_فاليدات` | `wsme.types.IPv6AddressType.validate` | دالة |
| `وسم_أنواع_أساس` | `wsme.types.Base` | دالة |
| `وسم_أنواع_أساس_ميتا` | `wsme.types.BaseMeta` | دالة |
| `وسم_أنواع_اري_نوع` | `wsme.types.ArrayType` | دالة |
| `وسم_أنواع_اري_نوع_عينة` | `wsme.types.ArrayType.sample` | دالة |
| `وسم_أنواع_اري_نوع_فاليدات` | `wsme.types.ArrayType.validate` | دالة |
| `وسم_أنواع_بيناري_نوع` | `wsme.types.BinaryType` | دالة |
| `وسم_أنواع_بيناري_نوع_توباسيتيب` | `wsme.types.BinaryType.tobasetype` | دالة |
| `وسم_أنواع_بيناري_نوع_فرومباسيتيب` | `wsme.types.BinaryType.frombasetype` | دالة |
| `وسم_أنواع_ديناميك_أساس` | `wsme.types.DynamicBase` | دالة |
| `وسم_أنواع_ديناميك_أساس_أضف_اتريبوتيس` | `wsme.types.DynamicBase.add_attributes` | دالة |
| `وسم_أنواع_رتّب_اتريبوتيس` | `wsme.types.sort_attributes` | دالة |
| `وسم_أنواع_ريجيستري` | `wsme.types.Registry` | دالة |
| `وسم_أنواع_ريجيستري_ريجيستير` | `wsme.types.Registry.register` | دالة |
| `وسم_أنواع_ريجيستري_ريريجيستير` | `wsme.types.Registry.reregister` | دالة |
| `وسم_أنواع_ريجيستري_ريسولف_نوع` | `wsme.types.Registry.resolve_type` | دالة |
| `وسم_أنواع_ريجيستري_لوكوب` | `wsme.types.Registry.lookup` | دالة |
| `وسم_أنواع_ريجيستير_نوع` | `wsme.types.register_type` | دالة |
| `وسم_أنواع_فاليدات_قيمة` | `wsme.types.validate_value` | دالة |
| `وسم_أنواع_قائمة_اتريبوتيس` | `wsme.types.list_attributes` | دالة |
| `وسم_أنواع_قاموس_نوع` | `wsme.types.DictType` | دالة |
| `وسم_أنواع_قاموس_نوع_عينة` | `wsme.types.DictType.sample` | دالة |
| `وسم_أنواع_قاموس_نوع_فاليدات` | `wsme.types.DictType.validate` | دالة |
| `وسم_أنواع_ماك_داتاهولدير` | `wsme.types.make_dataholder` | دالة |
| `وسم_أنواع_ملف` | `wsme.types.File` | دالة |
| `وسم_أنواع_نص_نوع` | `wsme.types.StringType` | دالة |
| `وسم_أنواع_نص_نوع_فاليدات` | `wsme.types.StringType.validate` | دالة |
| `وسم_أنواع_وساتر` | `wsme.types.wsattr` | دالة |
| `وسم_أنواع_وسبروبيرتي` | `wsme.types.wsproperty` | دالة |
| `وسم_أنواع_وسير_نوع` | `wsme.types.UserType` | دالة |
| `وسم_أنواع_وسير_نوع_توباسيتيب` | `wsme.types.UserType.tobasetype` | دالة |
| `وسم_أنواع_وسير_نوع_فاليدات` | `wsme.types.UserType.validate` | دالة |
| `وسم_أنواع_وسير_نوع_فرومباسيتيب` | `wsme.types.UserType.frombasetype` | دالة |
| `وسم_أنواع_ونسيت_نوع` | `wsme.types.UnsetType` | دالة |
| `وسم_أنواع_ويد_نوع` | `wsme.types.UuidType` | دالة |
| `وسم_أنواع_ويد_نوع_فاليدات` | `wsme.types.UuidType.validate` | دالة |
| `وسم_أنواع_يساري` | `wsme.types.isarray` | دالة |
| `وسم_أنواع_يسديكت` | `wsme.types.isdict` | دالة |
| `وسم_أنواع_يسكومبليكس` | `wsme.types.iscomplex` | دالة |
| `وسم_أنواع_يسوساتر` | `wsme.types.iswsattr` | دالة |
| `وسم_أنواع_يسوسيرتيب` | `wsme.types.isusertype` | دالة |
| `وسم_أنواع_ينتيجير_نوع` | `wsme.types.IntegerType` | دالة |
| `وسم_أنواع_ينتيجير_نوع_فاليدات` | `wsme.types.IntegerType.validate` | دالة |
| `وسم_أنواع_ينتيجير_نوع_فرومباسيتيب` | `wsme.types.IntegerType.frombasetype` | دالة |
| `وسم_أنواع_ينسبيكت_كلاس` | `wsme.types.inspect_class` | دالة |
| `وسم_أنواع_ينوم` | `wsme.types.Enum` | دالة |
| `وسم_أنواع_ينوم_توباسيتيب` | `wsme.types.Enum.tobasetype` | دالة |
| `وسم_أنواع_ينوم_فاليدات` | `wsme.types.Enum.validate` | دالة |
| `وسم_أنواع_ينوم_فرومباسيتيب` | `wsme.types.Enum.frombasetype` | دالة |
| `وسم_ابي_جيتارجسبيك` | `wsme.api.getargspec` | دالة |
| `وسم_ابي_ريسبونس` | `wsme.api.Response` | دالة |
| `وسم_ابي_سيجناتور` | `wsme.api.signature` | دالة |
| `وسم_ابي_فورمات_استثناء` | `wsme.api.format_exception` | دالة |
| `وسم_ابي_فونكتيون_ارجومينت` | `wsme.api.FunctionArgument` | دالة |
| `وسم_ابي_فونكتيون_ارجومينت_ريسولف_نوع` | `wsme.api.FunctionArgument.resolve_type` | دالة |
| `وسم_ابي_فونكتيون_ديفينيتيون` | `wsme.api.FunctionDefinition` | دالة |
| `وسم_ابي_فونكتيون_ديفينيتيون_جلب` | `wsme.api.FunctionDefinition.get` | دالة |
| `وسم_ابي_فونكتيون_ديفينيتيون_جلب_ارج` | `wsme.api.FunctionDefinition.get_arg` | دالة |
| `وسم_ابي_فونكتيون_ديفينيتيون_ريسولف_أنواع` | `wsme.api.FunctionDefinition.resolve_types` | دالة |
| `وسم_ابي_فونكتيون_ديفينيتيون_ضبط_ارج_أنواع` | `wsme.api.FunctionDefinition.set_arg_types` | دالة |
| `وسم_ابي_فونكتيون_ديفينيتيون_ضبط_خيارات` | `wsme.api.FunctionDefinition.set_options` | دالة |
| `وسم_ابي_ورابفونك` | `wsme.api.wrapfunc` | دالة |
| `وسم_ابي_يسوسميفونكتيون` | `wsme.api.iswsmefunction` | دالة |
| `وسم_بروتوكول_استدعاء_كونتيكست` | `wsme.protocol.CallContext` | دالة |
| `وسم_بروتوكول_بروتوكول` | `wsme.protocol.Protocol` | دالة |
| `وسم_بروتوكول_بروتوكول_اقرأ_ارجومينتس` | `wsme.protocol.Protocol.read_arguments` | دالة |
| `وسم_بروتوكول_بروتوكول_اكسيبت` | `wsme.protocol.Protocol.accept` | دالة |
| `وسم_بروتوكول_بروتوكول_تكرار_راوتيس` | `wsme.protocol.Protocol.iter_routes` | دالة |
| `وسم_بروتوكول_بروتوكول_تكرار_كالس` | `wsme.protocol.Protocol.iter_calls` | دالة |
| `وسم_بروتوكول_بروتوكول_ريسولف_مسار` | `wsme.protocol.Protocol.resolve_path` | دالة |
| `وسم_بروتوكول_بروتوكول_يكستراكت_مسار` | `wsme.protocol.Protocol.extract_path` | دالة |
| `وسم_بروتوكول_بروتوكول_ينكود_عينة_بارامس` | `wsme.protocol.Protocol.encode_sample_params` | دالة |
| `وسم_بروتوكول_بروتوكول_ينكود_عينة_قيمة` | `wsme.protocol.Protocol.encode_sample_value` | دالة |
| `وسم_بروتوكول_بروتوكول_ينكود_عينة_نتيجة` | `wsme.protocol.Protocol.encode_sample_result` | دالة |
| `وسم_بروتوكول_بروتوكول_ينكود_نتيجة` | `wsme.protocol.Protocol.encode_result` | دالة |
| `وسم_بروتوكول_جيتبروتوكول` | `wsme.protocol.getprotocol` | دالة |
| `وسم_بروتوكول_ريجيستير_بروتوكول` | `wsme.protocol.register_protocol` | دالة |
| `وسم_بروتوكول_ميديا_نوع_اكسيبت` | `wsme.protocol.media_type_accept` | دالة |
| `وسم_بروتوكول_وبجيكت_قاموس` | `wsme.protocol.ObjectDict` | دالة |
| `وسم_بروتوكول_يكسبوس` | `wsme.protocol.expose` | دالة |
| `وسم_روت_WS_روت` | `wsme.root.WSRoot` | دالة |
| `وسم_روت_WS_روت_ادبروتوكول` | `wsme.root.WSRoot.addprotocol` | دالة |
| `وسم_روت_WS_روت_بداية` | `wsme.root.WSRoot.begin` | دالة |
| `وسم_روت_WS_روت_جد_راوت` | `wsme.root.WSRoot.find_route` | دالة |
| `وسم_روت_WS_روت_جيتابي` | `wsme.root.WSRoot.getapi` | دالة |
| `وسم_روت_WS_روت_وسجياب` | `wsme.root.WSRoot.wsgiapp` | دالة |
| `وسم_روت_افتراضي_بريبار_ريسبونس_بودي` | `wsme.root.default_prepare_response_body` | دالة |
| `وسم_روت_دومي_ترانساكتيون` | `wsme.root.DummyTransaction` | دالة |
| `وسم_روت_دومي_ترانساكتيون_ابورت` | `wsme.root.DummyTransaction.abort` | دالة |
| `وسم_روت_دومي_ترانساكتيون_كوميت` | `wsme.root.DummyTransaction.commit` | دالة |
| `وسم_رونتيم_تشيك_ارجومينتس` | `wsme.runtime.check_arguments` | دالة |
| `وسم_ريست_ارجس_ارجس_فروم_ارجس` | `wsme.rest.args.args_from_args` | دالة |
| `وسم_ريست_ارجس_ارجس_فروم_بارامس` | `wsme.rest.args.args_from_params` | دالة |
| `وسم_ريست_ارجس_ارجس_فروم_بودي` | `wsme.rest.args.args_from_body` | دالة |
| `وسم_ريست_ارجس_اري_فروم_بارام` | `wsme.rest.args.array_from_param` | دالة |
| `وسم_ريست_ارجس_اري_فروم_بارامس` | `wsme.rest.args.array_from_params` | دالة |
| `وسم_ريست_ارجس_تاريخ_فروم_بارام` | `wsme.rest.args.date_from_param` | دالة |
| `وسم_ريست_ارجس_تاريخ_ووقت_فروم_بارام` | `wsme.rest.args.datetime_from_param` | دالة |
| `وسم_ريست_ارجس_جلب_ارجس` | `wsme.rest.args.get_args` | دالة |
| `وسم_ريست_ارجس_فيليتيب_فروم_بارام` | `wsme.rest.args.filetype_from_param` | دالة |
| `وسم_ريست_ارجس_قاموس_فروم_بارامس` | `wsme.rest.args.dict_from_params` | دالة |
| `وسم_ريست_ارجس_كومبين_ارجس` | `wsme.rest.args.combine_args` | دالة |
| `وسم_ريست_ارجس_وسيرتيب_فروم_بارام` | `wsme.rest.args.usertype_from_param` | دالة |
| `وسم_ريست_ارجس_وسيرتيب_فروم_بارامس` | `wsme.rest.args.usertype_from_params` | دالة |
| `وسم_ريست_ارجس_وقت_فروم_بارام` | `wsme.rest.args.time_from_param` | دالة |
| `وسم_ريست_بروتوكول_ريست_بروتوكول` | `wsme.rest.protocol.RestProtocol` | دالة |
| `وسم_ريست_بروتوكول_ريست_بروتوكول_اقرأ_ارجومينتس` | `wsme.rest.protocol.RestProtocol.read_arguments` | دالة |
| `وسم_ريست_بروتوكول_ريست_بروتوكول_اكسيبت` | `wsme.rest.protocol.RestProtocol.accept` | دالة |
| `وسم_ريست_بروتوكول_ريست_بروتوكول_تكرار_كالس` | `wsme.rest.protocol.RestProtocol.iter_calls` | دالة |
| `وسم_ريست_بروتوكول_ريست_بروتوكول_يكستراكت_مسار` | `wsme.rest.protocol.RestProtocol.extract_path` | دالة |
| `وسم_ريست_بروتوكول_ريست_بروتوكول_ينكود_خطأ` | `wsme.rest.protocol.RestProtocol.encode_error` | دالة |
| `وسم_ريست_بروتوكول_ريست_بروتوكول_ينكود_نتيجة` | `wsme.rest.protocol.RestProtocol.encode_result` | دالة |
| `وسم_ريست_جسون_اري_توجسون` | `wsme.rest.json.array_tojson` | دالة |
| `وسم_ريست_جسون_اري_فرومجسون` | `wsme.rest.json.array_fromjson` | دالة |
| `وسم_ريست_جسون_بارس` | `wsme.rest.json.parse` | دالة |
| `وسم_ريست_جسون_بايتات_توجسون` | `wsme.rest.json.bytes_tojson` | دالة |
| `وسم_ريست_جسون_تاريخ_توجسون` | `wsme.rest.json.date_tojson` | دالة |
| `وسم_ريست_جسون_تاريخ_فرومجسون` | `wsme.rest.json.date_fromjson` | دالة |
| `وسم_ريست_جسون_تاريخ_ووقت_توجسون` | `wsme.rest.json.datetime_tojson` | دالة |
| `وسم_ريست_جسون_تاريخ_ووقت_فرومجسون` | `wsme.rest.json.datetime_fromjson` | دالة |
| `وسم_ريست_جسون_ديسيمال_توجسون` | `wsme.rest.json.decimal_tojson` | دالة |
| `وسم_ريست_جسون_ديسيمال_فرومجسون` | `wsme.rest.json.decimal_fromjson` | دالة |
| `وسم_ريست_جسون_قاموس_توجسون` | `wsme.rest.json.dict_tojson` | دالة |
| `وسم_ريست_جسون_قاموس_فرومجسون` | `wsme.rest.json.dict_fromjson` | دالة |
| `وسم_ريست_جسون_منطقي_فرومجسون` | `wsme.rest.json.bool_fromjson` | دالة |
| `وسم_ريست_جسون_نص_فرومجسون` | `wsme.rest.json.str_fromjson` | دالة |
| `وسم_ريست_جسون_نص_فرومجسون_2` | `wsme.rest.json.text_fromjson` | دالة |
| `وسم_ريست_جسون_نوميريك_فرومجسون` | `wsme.rest.json.numeric_fromjson` | دالة |
| `وسم_ريست_جسون_وقت_توجسون` | `wsme.rest.json.time_tojson` | دالة |
| `وسم_ريست_جسون_وقت_فرومجسون` | `wsme.rest.json.time_fromjson` | دالة |
| `وسم_ريست_جسون_ينكود_خطأ` | `wsme.rest.json.encode_error` | دالة |
| `وسم_ريست_جسون_ينكود_عينة_بارامس` | `wsme.rest.json.encode_sample_params` | دالة |
| `وسم_ريست_جسون_ينكود_عينة_قيمة` | `wsme.rest.json.encode_sample_value` | دالة |
| `وسم_ريست_جسون_ينكود_عينة_نتيجة` | `wsme.rest.json.encode_sample_result` | دالة |
| `وسم_ريست_جسون_ينكود_نتيجة` | `wsme.rest.json.encode_result` | دالة |
| `وسم_ريست_سكان_ابي` | `wsme.rest.scan_api` | دالة |
| `وسم_ريست_فاليدات` | `wsme.rest.validate` | دالة |
| `وسم_ريست_كسمل_اري_توكسمل` | `wsme.rest.xml.array_toxml` | دالة |
| `وسم_ريست_كسمل_اري_فرومكسمل` | `wsme.rest.xml.array_fromxml` | دالة |
| `وسم_ريست_كسمل_بارس` | `wsme.rest.xml.parse` | دالة |
| `وسم_ريست_كسمل_بايتات_توكسمل` | `wsme.rest.xml.bytes_toxml` | دالة |
| `وسم_ريست_كسمل_تاريخ_توكسمل` | `wsme.rest.xml.date_toxml` | دالة |
| `وسم_ريست_كسمل_تاريخ_فرومكسمل` | `wsme.rest.xml.date_fromxml` | دالة |
| `وسم_ريست_كسمل_تاريخ_ووقت_توكسمل` | `wsme.rest.xml.datetime_toxml` | دالة |
| `وسم_ريست_كسمل_تاريخ_ووقت_فرومكسمل` | `wsme.rest.xml.datetime_fromxml` | دالة |
| `وسم_ريست_كسمل_قاموس_توكسمل` | `wsme.rest.xml.dict_toxml` | دالة |
| `وسم_ريست_كسمل_قاموس_فرومكسمل` | `wsme.rest.xml.dict_fromxml` | دالة |
| `وسم_ريست_كسمل_كسمل_يندينت` | `wsme.rest.xml.xml_indent` | دالة |
| `وسم_ريست_كسمل_منطقي_توكسمل` | `wsme.rest.xml.bool_toxml` | دالة |
| `وسم_ريست_كسمل_منطقي_فرومكسمل` | `wsme.rest.xml.bool_fromxml` | دالة |
| `وسم_ريست_كسمل_وقت_فرومكسمل` | `wsme.rest.xml.time_fromxml` | دالة |
| `وسم_ريست_كسمل_ونيكود_فرومكسمل` | `wsme.rest.xml.unicode_fromxml` | دالة |
| `وسم_ريست_كسمل_ينكود_خطأ` | `wsme.rest.xml.encode_error` | دالة |
| `وسم_ريست_كسمل_ينكود_عينة_بارامس` | `wsme.rest.xml.encode_sample_params` | دالة |
| `وسم_ريست_كسمل_ينكود_عينة_قيمة` | `wsme.rest.xml.encode_sample_value` | دالة |
| `وسم_ريست_كسمل_ينكود_عينة_نتيجة` | `wsme.rest.xml.encode_sample_result` | دالة |
| `وسم_ريست_كسمل_ينكود_نتيجة` | `wsme.rest.xml.encode_result` | دالة |
| `وسم_ريست_يكسبوس` | `wsme.rest.expose` | دالة |
| `وسم_ريست_يكسبوس_احذف` | `wsme.rest.expose.delete` | دالة |
| `وسم_ريست_يكسبوس_بوت` | `wsme.rest.expose.put` | دالة |
| `وسم_ريست_يكسبوس_بوست` | `wsme.rest.expose.post` | دالة |
| `وسم_ريست_يكسبوس_جلب` | `wsme.rest.expose.get` | دالة |
| `وسم_ريست_يكسبوس_ويث_ميثود` | `wsme.rest.expose.with_method` | دالة |
| `وسم_وتيلس_بارس_يسوتيم` | `wsme.utils.parse_isotime` | دالة |
| `وسم_وتيلس_بارس_يسودات` | `wsme.utils.parse_isodate` | دالة |
| `وسم_وتيلس_بارس_يسوداتيتيم` | `wsme.utils.parse_isodatetime` | دالة |
| `وسم_وتيلس_هل_فاليد_كود` | `wsme.utils.is_valid_code` | دالة |
| `وسم_وتيلس_هل_كلينت_خطأ` | `wsme.utils.is_client_error` | دالة |
| `وسم_يكسك_كلينت_سيد_خطأ` | `wsme.exc.ClientSideError` | دالة |
| `وسم_يكسك_ميسينج_ارجومينت` | `wsme.exc.MissingArgument` | دالة |
| `وسم_يكسك_ونكنون_اتريبوت` | `wsme.exc.UnknownAttribute` | دالة |
| `وسم_يكسك_ونكنون_اتريبوت_أضف_فيلدنام` | `wsme.exc.UnknownAttribute.add_fieldname` | دالة |
| `وسم_يكسك_ونكنون_ارجومينت` | `wsme.exc.UnknownArgument` | دالة |
| `وسم_يكسك_ونكنون_فونكتيون` | `wsme.exc.UnknownFunction` | دالة |
| `وسم_يكسك_ينفاليد_ينبوت` | `wsme.exc.InvalidInput` | دالة |
| `وسم_ريست_ابيباث_ماكسلين` | `wsme.rest.APIPATH_MAXLEN` | ثابت |
| `وسم_ريست_ارجس_ARRAY_MAX_SIZE` | `wsme.rest.args.ARRAY_MAX_SIZE` | ثابت |
