"""مولّد تلقائياً — مكتبة open_data_contract_standard لـ APL.

مكتبة open_data_contract_standard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية open_data_contract_standard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPEN_DATA_CONTRACT_STANDARD_FUNCS = {
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_افتح_بيانات_كونتراكت_ستاندارد": "open_data_contract_standard.model.OpenDataContractStandard",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_افتح_بيانات_كونتراكت_ستاندارد_إلى_يامل": "open_data_contract_standard.model.OpenDataContractStandard.to_yaml",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_افتح_بيانات_كونتراكت_ستاندارد_جسون_ستشيما": "open_data_contract_standard.model.OpenDataContractStandard.json_schema",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_افتح_بيانات_كونتراكت_ستاندارد_فروم_ملف": "open_data_contract_standard.model.OpenDataContractStandard.from_file",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_افتح_بيانات_كونتراكت_ستاندارد_فروم_نص": "open_data_contract_standard.model.OpenDataContractStandard.from_string",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_اوثوريتاتيف_ديفينيتيون": "open_data_contract_standard.model.AuthoritativeDefinition",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_بريسينج": "open_data_contract_standard.model.Pricing",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_بيانات_كواليتي": "open_data_contract_standard.model.DataQuality",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_تيم": "open_data_contract_standard.model.Team",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_تيم_ميمبير": "open_data_contract_standard.model.TeamMember",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_ديسكريبتيون": "open_data_contract_standard.model.Description",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_رول": "open_data_contract_standard.model.Role",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_ريلاتيونشيب": "open_data_contract_standard.model.Relationship",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_ستشيما_بروبيرتي": "open_data_contract_standard.model.SchemaProperty",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_ستشيما_وبجيكت": "open_data_contract_standard.model.SchemaObject",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_سوبورت": "open_data_contract_standard.model.Support",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_سيرفير": "open_data_contract_standard.model.Server",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_سيرفيك_ليفيل_اجريمينت_بروبيرتي": "open_data_contract_standard.model.ServiceLevelAgreementProperty",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_سينونيم": "open_data_contract_standard.model.Synonym",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_طبّق_ديفينيتيون": "open_data_contract_standard.model.MapDefinition",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_فيريفيد_ستاتيمينت": "open_data_contract_standard.model.VerifiedStatement",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_كوستوم_بروبيرتي": "open_data_contract_standard.model.CustomProperty",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_كونتيكست": "open_data_contract_standard.model.Context",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_كونسترينت": "open_data_contract_standard.model.Constraint",
    "افتح_بيانات_كونتراكت_ستاندارد_موديل_ينوم_قيمة": "open_data_contract_standard.model.EnumValue",
}

OPEN_DATA_CONTRACT_STANDARD_CONSTS = {
}

IMPORT_MODULES = ['open_data_contract_standard', 'open_data_contract_standard.model']
IMPORT_CHECK = r"(?<![\w.])(?:open_data_contract_standard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPEN_DATA_CONTRACT_STANDARD_HELP = [
    "# open_data_contract_standard - مكتبة open_data_contract_standard للغة APL",
]

_OPEN_DATA_CONTRACT_STANDARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _open_data_contract_standard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPEN_DATA_CONTRACT_STANDARD_CONSTS:
        return OPEN_DATA_CONTRACT_STANDARD_CONSTS[word]
    if word in OPEN_DATA_CONTRACT_STANDARD_FUNCS:
        return OPEN_DATA_CONTRACT_STANDARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPEN_DATA_CONTRACT_STANDARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPEN_DATA_CONTRACT_STANDARD_TOKEN.sub(_open_data_contract_standard_replace, text)
