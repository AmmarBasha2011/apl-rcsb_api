"""مولّد تلقائياً — مكتبة rcsb_api لـ APL.

مكتبة rcsbapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rcsbapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RCSB_API_FUNCS = {
    "ركسبابي_إعداد_إعداد": "rcsbapi.config.Config",
    "ركسبابي_بيانات_بيانات_ستشيما_بيانات_API_ينومس": "rcsbapi.data.data_schema.DataAPIEnums",
    "ركسبابي_بيانات_بيانات_ستشيما_بيانات_ستشيما": "rcsbapi.data.data_schema.DataSchema",
    "ركسبابي_بيانات_بيانات_ستشيما_بيانات_ستشيما_جد_فيلد_ناميس": "rcsbapi.data.data_schema.DataSchema.find_field_names",
    "ركسبابي_بيانات_بيانات_ستشيما_بيانات_ستشيما_فيتش_ستشيما": "rcsbapi.data.data_schema.DataSchema.fetch_schema",
    "ركسبابي_بيانات_بيانات_ستشيما_بيانات_ستشيما_كونستروكت_كويري": "rcsbapi.data.data_schema.DataSchema.construct_query",
    "ركسبابي_بيانات_بيانات_كويري_بيانات_كويري": "rcsbapi.data.data_query.DataQuery",
    "ركسبابي_بيانات_بيانات_كويري_بيانات_كويري_جلب_ريتورن_بيانات_قائمة": "rcsbapi.data.data_query.DataQuery.get_return_data_list",
    "ركسبابي_بيانات_بيانات_كويري_بيانات_كويري_جلب_ريسبونس": "rcsbapi.data.data_query.DataQuery.get_response",
    "ركسبابي_بيانات_بيانات_كويري_بيانات_كويري_جلب_كويري": "rcsbapi.data.data_query.DataQuery.get_query",
    "ركسبابي_بيانات_بيانات_كويري_بيانات_كويري_جلب_يديتور_لينك": "rcsbapi.data.data_query.DataQuery.get_editor_link",
    "ركسبابي_بيانات_بيانات_كويري_بيانات_كويري_جلب_ينبوت_نوع": "rcsbapi.data.data_query.DataQuery.get_input_type",
    "ركسبابي_بيانات_بيانات_كويري_بيانات_كويري_جلب_ينبوت_يدس": "rcsbapi.data.data_query.DataQuery.get_input_ids",
    "ركسبابي_بيانات_بيانات_كويري_بيانات_كويري_يكسيك": "rcsbapi.data.data_query.DataQuery.exec",
    "ركسبابي_بيانات_بيانات_كويري_كل_ستروكتوريس": "rcsbapi.data.data_query.AllStructures",
    "ركسبابي_بيانات_بيانات_كويري_كل_ستروكتوريس_جلب_كل_يدس": "rcsbapi.data.data_query.AllStructures.get_all_ids",
    "ركسبابي_بيانات_بيانات_كويري_كل_ستروكتوريس_ريلود": "rcsbapi.data.data_query.AllStructures.reload",
    "ركسبابي_تسلسل_تسلسل_ستشيما_تسلسل_ستشيما": "rcsbapi.sequence.seq_schema.SeqSchema",
    "ركسبابي_تسلسل_تسلسل_ستشيما_تسلسل_ستشيما_جد_فيلد_ناميس": "rcsbapi.sequence.seq_schema.SeqSchema.find_field_names",
    "ركسبابي_تسلسل_تسلسل_ستشيما_تسلسل_ستشيما_فيتش_ستشيما": "rcsbapi.sequence.seq_schema.SeqSchema.fetch_schema",
    "ركسبابي_تسلسل_تسلسل_ستشيما_تسلسل_ستشيما_كونستروكت_كويري": "rcsbapi.sequence.seq_schema.SeqSchema.construct_query",
    "ركسبابي_تسلسل_تسلسل_كويري_اليجنمينتس": "rcsbapi.sequence.seq_query.Alignments",
    "ركسبابي_تسلسل_تسلسل_كويري_اليجنمينتس_إلى_قاموس": "rcsbapi.sequence.seq_query.Alignments.to_dict",
    "ركسبابي_تسلسل_تسلسل_كويري_انوتاتيون_صفّي_ينبوت": "rcsbapi.sequence.seq_query.AnnotationFilterInput",
    "ركسبابي_تسلسل_تسلسل_كويري_انوتاتيون_صفّي_ينبوت_إلى_نص": "rcsbapi.sequence.seq_query.AnnotationFilterInput.to_string",
    "ركسبابي_تسلسل_تسلسل_كويري_انوتاتيونس": "rcsbapi.sequence.seq_query.Annotations",
    "ركسبابي_تسلسل_تسلسل_كويري_انوتاتيونس_إلى_قاموس": "rcsbapi.sequence.seq_query.Annotations.to_dict",
    "ركسبابي_تسلسل_تسلسل_كويري_تسلسل_كويري": "rcsbapi.sequence.seq_query.SeqQuery",
    "ركسبابي_تسلسل_تسلسل_كويري_تسلسل_كويري_إلى_قاموس": "rcsbapi.sequence.seq_query.SeqQuery.to_dict",
    "ركسبابي_تسلسل_تسلسل_كويري_تسلسل_كويري_جلب_كويري": "rcsbapi.sequence.seq_query.SeqQuery.get_query",
    "ركسبابي_تسلسل_تسلسل_كويري_تسلسل_كويري_جلب_يديتور_لينك": "rcsbapi.sequence.seq_query.SeqQuery.get_editor_link",
    "ركسبابي_تسلسل_تسلسل_كويري_تسلسل_كويري_كونستروكت_كويري": "rcsbapi.sequence.seq_query.SeqQuery.construct_query",
    "ركسبابي_تسلسل_تسلسل_كويري_تسلسل_كويري_يكسيك": "rcsbapi.sequence.seq_query.SeqQuery.exec",
    "ركسبابي_تسلسل_تسلسل_كويري_تسلسل_ينومس": "rcsbapi.sequence.seq_query.SeqEnums",
    "ركسبابي_تسلسل_تسلسل_كويري_جمّع_اليجنمينتس": "rcsbapi.sequence.seq_query.GroupAlignments",
    "ركسبابي_تسلسل_تسلسل_كويري_جمّع_اليجنمينتس_إلى_قاموس": "rcsbapi.sequence.seq_query.GroupAlignments.to_dict",
    "ركسبابي_تسلسل_تسلسل_كويري_جمّع_انوتاتيونس": "rcsbapi.sequence.seq_query.GroupAnnotations",
    "ركسبابي_تسلسل_تسلسل_كويري_جمّع_انوتاتيونس_إلى_قاموس": "rcsbapi.sequence.seq_query.GroupAnnotations.to_dict",
    "ركسبابي_تسلسل_تسلسل_كويري_جمّع_انوتاتيونس_سوماري": "rcsbapi.sequence.seq_query.GroupAnnotationsSummary",
    "ركسبابي_تسلسل_تسلسل_كويري_جمّع_انوتاتيونس_سوماري_إلى_قاموس": "rcsbapi.sequence.seq_query.GroupAnnotationsSummary.to_dict",
    "ركسبابي_جرافقل_ستشيما_GQL_ستشيما": "rcsbapi.graphql_schema.GQLSchema",
    "ركسبابي_جرافقل_ستشيما_GQL_ستشيما_أضف_فيلد_ارجس": "rcsbapi.graphql_schema.GQLSchema.add_field_args",
    "ركسبابي_جرافقل_ستشيما_GQL_ستشيما_جد_باثس": "rcsbapi.graphql_schema.GQLSchema.find_paths",
    "ركسبابي_جرافقل_ستشيما_GQL_ستشيما_جد_فيلد_ناميس": "rcsbapi.graphql_schema.GQLSchema.find_field_names",
    "ركسبابي_جرافقل_ستشيما_GQL_ستشيما_جلب_ينبوت_يد_قاموس": "rcsbapi.graphql_schema.GQLSchema.get_input_id_dict",
    "ركسبابي_جرافقل_ستشيما_GQL_ستشيما_فيتش_ستشيما": "rcsbapi.graphql_schema.GQLSchema.fetch_schema",
    "ركسبابي_جرافقل_ستشيما_GQL_ستشيما_كونستروكت_كويري": "rcsbapi.graphql_schema.GQLSchema.construct_query",
    "ركسبابي_جرافقل_ستشيما_GQL_ستشيما_ماك_نوع_سوبجراف": "rcsbapi.graphql_schema.GQLSchema.make_type_subgraph",
    "ركسبابي_جرافقل_ستشيما_ستشيما_ينوم": "rcsbapi.graphql_schema.SchemaEnum",
    "ركسبابي_جرافقل_ستشيما_فيلد_نود": "rcsbapi.graphql_schema.FieldNode",
    "ركسبابي_جرافقل_ستشيما_فيلد_نود_ضبط_فهرس": "rcsbapi.graphql_schema.FieldNode.set_index",
    "ركسبابي_جرافقل_ستشيما_فيلد_نود_ضبط_من_كيند": "rcsbapi.graphql_schema.FieldNode.set_of_kind",
    "ركسبابي_جرافقل_ستشيما_نوع_نود": "rcsbapi.graphql_schema.TypeNode",
    "ركسبابي_جرافقل_ستشيما_نوع_نود_ضبط_فهرس": "rcsbapi.graphql_schema.TypeNode.set_index",
    "ركسبابي_جرافقل_ستشيما_نوع_نود_ضبط_فيلد_قائمة": "rcsbapi.graphql_schema.TypeNode.set_field_list",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما": "rcsbapi.search.search_schema.SearchSchema",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما_جمّع": "rcsbapi.search.search_schema.SearchSchemaGroup",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما_جمّع_جلب_اتريبوت_ديتيلس": "rcsbapi.search.search_schema.SearchSchemaGroup.get_attribute_details",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما_جمّع_جلب_اتريبوت_نوع": "rcsbapi.search.search_schema.SearchSchemaGroup.get_attribute_type",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما_جمّع_سيرتش": "rcsbapi.search.search_schema.SearchSchemaGroup.search",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما_جمّع_عناصر": "rcsbapi.search.search_schema.SearchSchemaGroup.items",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما_جمّع_قائمة": "rcsbapi.search.search_schema.SearchSchemaGroup.list",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما_جمّع_قيم": "rcsbapi.search.search_schema.SearchSchemaGroup.values",
    "ركسبابي_سيرتش_سيرتش_ستشيما_سيرتش_ستشيما_جمّع_مفاتيح": "rcsbapi.search.search_schema.SearchSchemaGroup.keys",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر": "rcsbapi.search.search_query.Attr",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_جريتير": "rcsbapi.search.search_query.Attr.greater",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_جريتير_ور_يكوال": "rcsbapi.search.search_query.Attr.greater_or_equal",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_ليس": "rcsbapi.search.search_query.Attr.less",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_ليس_ور_يكوال": "rcsbapi.search.search_query.Attr.less_or_equal",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_مدى": "rcsbapi.search.search_query.Attr.range",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_يحتوي_فراس": "rcsbapi.search.search_query.Attr.contains_phrase",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_يحتوي_كلمات": "rcsbapi.search.search_query.Attr.contains_words",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_يكساكت_طابق": "rcsbapi.search.search_query.Attr.exact_match",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_يكسيستس": "rcsbapi.search.search_query.Attr.exists",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_يكوالس": "rcsbapi.search.search_query.Attr.equals",
    "ركسبابي_سيرتش_سيرتش_كويري_اتر_ين": "rcsbapi.search.search_query.Attr.in_",
    "ركسبابي_سيرتش_سيرتش_كويري_اتريبوت_كويري": "rcsbapi.search.search_query.AttributeQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري": "rcsbapi.search.search_query.PartialQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_جريتير": "rcsbapi.search.search_query.PartialQuery.greater",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_جريتير_ور_يكوال": "rcsbapi.search.search_query.PartialQuery.greater_or_equal",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_ليس": "rcsbapi.search.search_query.PartialQuery.less",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_ليس_ور_يكوال": "rcsbapi.search.search_query.PartialQuery.less_or_equal",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_مدى": "rcsbapi.search.search_query.PartialQuery.range",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_يحتوي_فراس": "rcsbapi.search.search_query.PartialQuery.contains_phrase",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_يحتوي_كلمات": "rcsbapi.search.search_query.PartialQuery.contains_words",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_يكساكت_طابق": "rcsbapi.search.search_query.PartialQuery.exact_match",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_يكسيستس": "rcsbapi.search.search_query.PartialQuery.exists",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_يكوالس": "rcsbapi.search.search_query.PartialQuery.equals",
    "ركسبابي_سيرتش_سيرتش_كويري_بارتيال_كويري_ين": "rcsbapi.search.search_query.PartialQuery.in_",
    "ركسبابي_سيرتش_سيرتش_كويري_تسلسل_سيميلاريتي_كويري": "rcsbapi.search.search_query.SeqSimilarityQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_تسلسل_موتيف_كويري": "rcsbapi.search.search_query.SeqMotifQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_تشيم_سيميلاريتي_كويري": "rcsbapi.search.search_query.ChemSimilarityQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_تيرمينال": "rcsbapi.search.search_query.Terminal",
    "ركسبابي_سيرتش_سيرتش_كويري_تيرمينال_إلى_قاموس": "rcsbapi.search.search_query.Terminal.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_تيرمينال_صفّي": "rcsbapi.search.search_query.TerminalFilter",
    "ركسبابي_سيرتش_سيرتش_كويري_تيرمينال_صفّي_إلى_قاموس": "rcsbapi.search.search_query.TerminalFilter.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_جمّع": "rcsbapi.search.search_query.Group",
    "ركسبابي_سيرتش_سيرتش_كويري_جمّع_إلى_قاموس": "rcsbapi.search.search_query.Group.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_جمّع_جمّع": "rcsbapi.search.search_query.Group.group",
    "ركسبابي_سيرتش_سيرتش_كويري_جمّع_حسب": "rcsbapi.search.search_query.GroupBy",
    "ركسبابي_سيرتش_سيرتش_كويري_جمّع_حسب_إلى_قاموس": "rcsbapi.search.search_query.GroupBy.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_جمّع_صفّي": "rcsbapi.search.search_query.GroupFilter",
    "ركسبابي_سيرتش_سيرتش_كويري_جمّع_صفّي_إلى_قاموس": "rcsbapi.search.search_query.GroupFilter.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_رانكينج_كريتيريا_نوع": "rcsbapi.search.search_query.RankingCriteriaType",
    "ركسبابي_سيرتش_سيرتش_كويري_رانكينج_كريتيريا_نوع_إلى_قاموس": "rcsbapi.search.search_query.RankingCriteriaType.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_رتّب": "rcsbapi.search.search_query.Sort",
    "ركسبابي_سيرتش_سيرتش_كويري_رتّب_إلى_قاموس": "rcsbapi.search.search_query.Sort.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_ريكويست_خيار": "rcsbapi.search.search_query.RequestOption",
    "ركسبابي_سيرتش_سيرتش_كويري_ريكويست_خيار_إلى_قاموس": "rcsbapi.search.search_query.RequestOption.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_ستروكت_سيميلاريتي_كويري": "rcsbapi.search.search_query.StructSimilarityQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_ستروكت_موتيف_ريسيدوي": "rcsbapi.search.search_query.StructMotifResidue",
    "ركسبابي_سيرتش_سيرتش_كويري_ستروكت_موتيف_ريسيدوي_إلى_قاموس": "rcsbapi.search.search_query.StructMotifResidue.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_ستروكت_موتيف_كويري": "rcsbapi.search.search_query.StructMotifQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_سيرتش_كويري": "rcsbapi.search.search_query.SearchQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_سيرتش_كويري_إلى_جسون": "rcsbapi.search.search_query.SearchQuery.to_json",
    "ركسبابي_سيرتش_سيرتش_كويري_سيرتش_كويري_إلى_قاموس": "rcsbapi.search.search_query.SearchQuery.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_سيرتش_كويري_اسيجن_يدس": "rcsbapi.search.search_query.SearchQuery.assign_ids",
    "ركسبابي_سيرتش_سيرتش_كويري_سيرتش_كويري_اند": "rcsbapi.search.search_query.SearchQuery.and_",
    "ركسبابي_سيرتش_سيرتش_كويري_سيرتش_كويري_ور": "rcsbapi.search.search_query.SearchQuery.or_",
    "ركسبابي_سيرتش_سيرتش_كويري_سيرتش_كويري_يكسيك": "rcsbapi.search.search_query.SearchQuery.exec",
    "ركسبابي_سيرتش_سيرتش_كويري_سيسيون": "rcsbapi.search.search_query.Session",
    "ركسبابي_سيرتش_سيرتش_كويري_سيسيون_إلى_قاموس": "rcsbapi.search.search_query.Session.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_سيسيون_جلب_كويري_بويلدير_لينك": "rcsbapi.search.search_query.Session.get_query_builder_link",
    "ركسبابي_سيرتش_سيرتش_كويري_سيسيون_جلب_يديتور_لينك": "rcsbapi.search.search_query.Session.get_editor_link",
    "ركسبابي_سيرتش_سيرتش_كويري_سيسيون_ماك_ويد": "rcsbapi.search.search_query.Session.make_uuid",
    "ركسبابي_سيرتش_سيرتش_كويري_سيسيون_يكويري": "rcsbapi.search.search_query.Session.iquery",
    "ركسبابي_سيرتش_سيرتش_كويري_صفّي_فاسيت": "rcsbapi.search.search_query.FilterFacet",
    "ركسبابي_سيرتش_سيرتش_كويري_صفّي_فاسيت_إلى_قاموس": "rcsbapi.search.search_query.FilterFacet.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_فاسيت": "rcsbapi.search.search_query.Facet",
    "ركسبابي_سيرتش_سيرتش_كويري_فاسيت_إلى_قاموس": "rcsbapi.search.search_query.Facet.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_فاسيت_مدى": "rcsbapi.search.search_query.FacetRange",
    "ركسبابي_سيرتش_سيرتش_كويري_فاسيت_مدى_إلى_قاموس": "rcsbapi.search.search_query.FacetRange.to_dict",
    "ركسبابي_سيرتش_سيرتش_كويري_قيمة": "rcsbapi.search.search_query.Value",
    "ركسبابي_سيرتش_سيرتش_كويري_ملف_وبلود": "rcsbapi.search.search_query.fileUpload",
    "ركسبابي_سيرتش_سيرتش_كويري_نص_كويري": "rcsbapi.search.search_query.TextQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_نيستيد_اتريبوت_كويري": "rcsbapi.search.search_query.NestedAttributeQuery",
    "ركسبابي_سيرتش_سيرتش_كويري_نيستيد_اتريبوت_كويري_تشيكير": "rcsbapi.search.search_query.NestedAttributeQueryChecker",
    "ركسبابي_سيرتش_سيرتش_كويري_نيستيد_اتريبوت_كويري_تشيكير_فاليدات": "rcsbapi.search.search_query.NestedAttributeQueryChecker.validate",
    "ركسبابي_كونست_كونست": "rcsbapi.const.Const",
    "ركسبابي_موديل_موديل_ستشيما_موديل_ستشيما": "rcsbapi.model.model_schema.ModelSchema",
    "ركسبابي_موديل_موديل_ستشيما_موديل_ستشيما_إلى_ينتيرنال_ستشيما": "rcsbapi.model.model_schema.ModelSchema.to_internal_schema",
    "ركسبابي_موديل_موديل_ستشيما_موديل_ستشيما_جلب_بارام_قاموس": "rcsbapi.model.model_schema.ModelSchema.get_param_dict",
    "ركسبابي_موديل_موديل_ستشيما_موديل_ستشيما_ريسولف_باراميتير": "rcsbapi.model.model_schema.ModelSchema.resolve_parameter",
    "ركسبابي_موديل_موديل_ستشيما_موديل_ستشيما_يكستراكت_باراميتيرس": "rcsbapi.model.model_schema.ModelSchema.extract_parameters",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري": "rcsbapi.model.model_query.ModelQuery",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_اتومس": "rcsbapi.model.model_query.ModelQuery.get_atoms",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_اسيمبلي": "rcsbapi.model.model_query.ModelQuery.get_assembly",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_ريسيدوي_سوراوندينجس": "rcsbapi.model.model_query.ModelQuery.get_residue_surroundings",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_ريسيدوي_ينتيراكتيون": "rcsbapi.model.model_query.ModelQuery.get_residue_interaction",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_سوراوندينج_ليجاندس": "rcsbapi.model.model_query.ModelQuery.get_surrounding_ligands",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_سيميتري_ماتيس": "rcsbapi.model.model_query.ModelQuery.get_symmetry_mates",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_فول_ستروكتور": "rcsbapi.model.model_query.ModelQuery.get_full_structure",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_ليجاند": "rcsbapi.model.model_query.ModelQuery.get_ligand",
    "ركسبابي_موديل_موديل_كويري_موديل_كويري_جلب_مولتيبل_ستروكتوريس": "rcsbapi.model.model_query.ModelQuery.get_multiple_structures",
}

RCSB_API_CONSTS = {
    "ركسبابي_إعداد_إعداد_API_مهلة": "rcsbapi.config.Config.API_TIMEOUT",
    "ركسبابي_إعداد_إعداد_DATA_API_BATCH_ID_SIZE": "rcsbapi.config.Config.DATA_API_BATCH_ID_SIZE",
    "ركسبابي_إعداد_إعداد_DATA_API_INPUT_ID_LIMIT": "rcsbapi.config.Config.DATA_API_INPUT_ID_LIMIT",
    "ركسبابي_إعداد_إعداد_DATA_API_MAX_كونكورينت_ريكويستس": "rcsbapi.config.Config.DATA_API_MAX_CONCURRENT_REQUESTS",
    "ركسبابي_إعداد_إعداد_DATA_API_ريكويستس_PER_ثانية": "rcsbapi.config.Config.DATA_API_REQUESTS_PER_SECOND",
    "ركسبابي_إعداد_إعداد_MAX_ريتريس": "rcsbapi.config.Config.MAX_RETRIES",
    "ركسبابي_إعداد_إعداد_MODEL_API_ريكويستس_PER_ثانية": "rcsbapi.config.Config.MODEL_API_REQUESTS_PER_SECOND",
    "ركسبابي_إعداد_إعداد_RETRY_باكوف": "rcsbapi.config.Config.RETRY_BACKOFF",
    "ركسبابي_إعداد_إعداد_سوبريس_اوتوكومبليت_وارنينج": "rcsbapi.config.Config.SUPPRESS_AUTOCOMPLETE_WARNING",
    "ركسبابي_إعداد_إعداد_سيرتش_API_ريكويستس_PER_ثانية": "rcsbapi.config.Config.SEARCH_API_REQUESTS_PER_SECOND",
    "ركسبابي_كونست_كونست_CHEM_SIM_سيرتش_سيرفيك": "rcsbapi.const.Const.CHEM_SIM_SEARCH_SERVICE",
    "ركسبابي_كونست_كونست_DATA_API_MAX_BATCH_ID_SIZE": "rcsbapi.const.Const.DATA_API_MAX_BATCH_ID_SIZE",
    "ركسبابي_كونست_كونست_DATA_API_جرافيقل_يندبوينت": "rcsbapi.const.Const.DATA_API_GRAPHIQL_ENDPOINT",
    "ركسبابي_كونست_كونست_DATA_API_ستشيما_BASE_URL": "rcsbapi.const.Const.DATA_API_SCHEMA_BASE_URL",
    "ركسبابي_كونست_كونست_DATA_API_ستشيما_DIR": "rcsbapi.const.Const.DATA_API_SCHEMA_DIR",
    "ركسبابي_كونست_كونست_DATA_API_ستشيما_فيلينام": "rcsbapi.const.Const.DATA_API_SCHEMA_FILENAME",
    "ركسبابي_كونست_كونست_DATA_API_يندبوينت": "rcsbapi.const.Const.DATA_API_ENDPOINT",
    "ركسبابي_كونست_كونست_FULL_TEXT_سيرتش_سيرفيك": "rcsbapi.const.Const.FULL_TEXT_SEARCH_SERVICE",
    "ركسبابي_كونست_كونست_RCSB_سيرتش_API_QUERY_URL": "rcsbapi.const.Const.RCSB_SEARCH_API_QUERY_URL",
    "ركسبابي_كونست_كونست_USER_AGENT": "rcsbapi.const.Const.USER_AGENT",
    "ركسبابي_كونست_كونست_تسلسل_API_جرافقل_يندبوينت": "rcsbapi.const.Const.SEQUENCE_API_GRAPHQL_ENDPOINT",
    "ركسبابي_كونست_كونست_تسلسل_API_جرافيقل_يندبوينت": "rcsbapi.const.Const.SEQUENCE_API_GRAPHIQL_ENDPOINT",
    "ركسبابي_كونست_كونست_تسلسل_API_ستشيما_DIR": "rcsbapi.const.Const.SEQUENCE_API_SCHEMA_DIR",
    "ركسبابي_كونست_كونست_تسلسل_API_ستشيما_فيلينام": "rcsbapi.const.Const.SEQUENCE_API_SCHEMA_FILENAME",
    "ركسبابي_كونست_كونست_تسلسل_API_يندبوينت": "rcsbapi.const.Const.SEQUENCE_API_ENDPOINT",
    "ركسبابي_كونست_كونست_تسلسل_سيرتش_MIN_NUM_OF_ريسيدويس": "rcsbapi.const.Const.SEQUENCE_SEARCH_MIN_NUM_OF_RESIDUES",
    "ركسبابي_كونست_كونست_تسلسل_سيرتش_سيرفيك": "rcsbapi.const.Const.SEQUENCE_SEARCH_SERVICE",
    "ركسبابي_كونست_كونست_تشيميكال_INDEX": "rcsbapi.const.Const.CHEMICAL_INDEX",
    "ركسبابي_كونست_كونست_تشيميكال_اتريبوت_سيرتش_سيرفيك": "rcsbapi.const.Const.CHEMICAL_ATTRIBUTE_SEARCH_SERVICE",
    "ركسبابي_كونست_كونست_ريتورن_UP_URL": "rcsbapi.const.Const.RETURN_UP_URL",
    "ركسبابي_كونست_كونست_ستروكت_MOTIF_MAX_ريسيدويس": "rcsbapi.const.Const.STRUCT_MOTIF_MAX_RESIDUES",
    "ركسبابي_كونست_كونست_ستروكت_MOTIF_MIN_ريسيدويس": "rcsbapi.const.Const.STRUCT_MOTIF_MIN_RESIDUES",
    "ركسبابي_كونست_كونست_ستروكت_SIM_سيرتش_سيرفيك": "rcsbapi.const.Const.STRUCT_SIM_SEARCH_SERVICE",
    "ركسبابي_كونست_كونست_ستروكتموتيف_سيرتش_سيرفيك": "rcsbapi.const.Const.STRUCTMOTIF_SEARCH_SERVICE",
    "ركسبابي_كونست_كونست_ستروكتور_INDEX": "rcsbapi.const.Const.STRUCTURE_INDEX",
    "ركسبابي_كونست_كونست_ستروكتور_اتريبوت_سيرتش_سيرفيك": "rcsbapi.const.Const.STRUCTURE_ATTRIBUTE_SEARCH_SERVICE",
    "ركسبابي_كونست_كونست_سيرتش_API_تشيميكال_اتريبوت_ستشيما_URL": "rcsbapi.const.Const.SEARCH_API_CHEMICAL_ATTRIBUTE_SCHEMA_URL",
    "ركسبابي_كونست_كونست_سيرتش_API_تشيميكال_اتريبوت_ستشيما_فيلينام": "rcsbapi.const.Const.SEARCH_API_CHEMICAL_ATTRIBUTE_SCHEMA_FILENAME",
    "ركسبابي_كونست_كونست_سيرتش_API_ريكويست_ستشيما_URL": "rcsbapi.const.Const.SEARCH_API_REQUEST_SCHEMA_URL",
    "ركسبابي_كونست_كونست_سيرتش_API_ستروكتور_اتريبوت_ستشيما_URL": "rcsbapi.const.Const.SEARCH_API_STRUCTURE_ATTRIBUTE_SCHEMA_URL",
    "ركسبابي_كونست_كونست_سيرتش_API_ستروكتور_اتريبوت_ستشيما_فيلينام": "rcsbapi.const.Const.SEARCH_API_STRUCTURE_ATTRIBUTE_SCHEMA_FILENAME",
    "ركسبابي_كونست_كونست_سيرتش_API_ستشيما_DIR": "rcsbapi.const.Const.SEARCH_API_SCHEMA_DIR",
    "ركسبابي_كونست_كونست_سيرتش_وبينابي_ستشيما_URL": "rcsbapi.const.Const.SEARCH_OPENAPI_SCHEMA_URL",
    "ركسبابي_كونست_كونست_سيقموتيف_سيرتش_MIN_تشاراكتيرس": "rcsbapi.const.Const.SEQMOTIF_SEARCH_MIN_CHARACTERS",
    "ركسبابي_كونست_كونست_سيقموتيف_سيرتش_سيرفيك": "rcsbapi.const.Const.SEQMOTIF_SEARCH_SERVICE",
    "ركسبابي_كونست_كونست_موديلسيرفير_API_BASE_URL": "rcsbapi.const.Const.MODELSERVER_API_BASE_URL",
    "ركسبابي_كونست_كونست_موديلسيرفير_API_ستشيما_URL": "rcsbapi.const.Const.MODELSERVER_API_SCHEMA_URL",
    "ركسبابي_كونست_كونست_موديلسيرفير_API_ستشيما_فيليباث": "rcsbapi.const.Const.MODELSERVER_API_SCHEMA_FILEPATH",
    "ركسبابي_كونست_كونست_وبلود_URL": "rcsbapi.const.Const.UPLOAD_URL",
}

IMPORT_MODULES = ['rcsbapi', 'rcsbapi.config', 'rcsbapi.const', 'rcsbapi.data.data_query', 'rcsbapi.data.data_schema', 'rcsbapi.graphql_schema', 'rcsbapi.model.model_query', 'rcsbapi.model.model_schema', 'rcsbapi.search.search_query', 'rcsbapi.search.search_schema', 'rcsbapi.sequence.seq_query', 'rcsbapi.sequence.seq_schema']
IMPORT_CHECK = r"(?<![\w.])(?:rcsbapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RCSB_API_HELP = [
    "# rcsb_api - مكتبة rcsbapi للغة APL",
]

_RCSB_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rcsb_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RCSB_API_CONSTS:
        return RCSB_API_CONSTS[word]
    if word in RCSB_API_FUNCS:
        return RCSB_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RCSB_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RCSB_API_TOKEN.sub(_rcsb_api_replace, text)
