"""مولّد تلقائياً — مكتبة amqp لـ APL.

بروتوكول AMQP.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية amqp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AMQP_FUNCS = {
    "إيه_إم_كيو_بي_باسيك_ميساج_ميساج": "amqp.basic_message.Message",
    "إيه_إم_كيو_بي_بروتوكول_باسيك_ريتورن_ت": "amqp.protocol.basic_return_t",
    "إيه_إم_كيو_بي_بروتوكول_كويوي_ديكلار_وك_ت": "amqp.protocol.queue_declare_ok_t",
    "إيه_إم_كيو_بي_ترانسبورت_SSL_ترانسبورت": "amqp.transport.SSLTransport",
    "إيه_إم_كيو_بي_ترانسبورت_TCP_ترانسبورت": "amqp.transport.TCPTransport",
    "إيه_إم_كيو_بي_ترانسبورت_إلى_هوست_بورت": "amqp.transport.to_host_port",
    "إيه_إم_كيو_بي_ترانسبورت_ترانسبورت": "amqp.transport.Transport",
    "إيه_إم_كيو_بي_تشانيل_V_ديبريكاتيون_وارنينج": "amqp.channel.VDeprecationWarning",
    "إيه_إم_كيو_بي_تشانيل_تشانيل": "amqp.channel.Channel",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_أغلق": "amqp.channel.Channel.close",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_افتح": "amqp.channel.Channel.open",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_استهلك": "amqp.channel.Channel.basic_consume",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_اك": "amqp.channel.Channel.basic_ack",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_بوبليش": "amqp.channel.Channel.basic_publish",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_بوبليش_كونفيرم": "amqp.channel.Channel.basic_publish_confirm",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_جلب": "amqp.channel.Channel.basic_get",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_ريجيكت": "amqp.channel.Channel.basic_reject",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_ريكوفير": "amqp.channel.Channel.basic_recover",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_ريكوفير_اسينك": "amqp.channel.Channel.basic_recover_async",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_قوس": "amqp.channel.Channel.basic_qos",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_كانسيل": "amqp.channel.Channel.basic_cancel",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_تكس_رولباك": "amqp.channel.Channel.tx_rollback",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_تكس_سيليكت": "amqp.channel.Channel.tx_select",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_تكس_كوميت": "amqp.channel.Channel.tx_commit",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_ثين": "amqp.channel.Channel.then",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_فلو": "amqp.channel.Channel.flow",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_كوليكت": "amqp.channel.Channel.collect",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_كونفيرم_سيليكت": "amqp.channel.Channel.confirm_select",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_احذف": "amqp.channel.Channel.queue_delete",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_بورج": "amqp.channel.Channel.queue_purge",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_بيند": "amqp.channel.Channel.queue_bind",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_ديكلار": "amqp.channel.Channel.queue_declare",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_ونبيند": "amqp.channel.Channel.queue_unbind",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_يكستشانج_احذف": "amqp.channel.Channel.exchange_delete",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_يكستشانج_بيند": "amqp.channel.Channel.exchange_bind",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_يكستشانج_ديكلار": "amqp.channel.Channel.exchange_declare",
    "إيه_إم_كيو_بي_تشانيل_تشانيل_يكستشانج_ونبيند": "amqp.channel.Channel.exchange_unbind",
    "إيه_إم_كيو_بي_ساسل_PLAIN": "amqp.sasl.PLAIN",
    "إيه_إم_كيو_بي_ساسل_PLAIN_بدء": "amqp.sasl.PLAIN.start",
    "إيه_إم_كيو_بي_ساسل_RAW": "amqp.sasl.RAW",
    "إيه_إم_كيو_بي_ساسل_RAW_بدء": "amqp.sasl.RAW.start",
    "إيه_إم_كيو_بي_ساسل_SASL": "amqp.sasl.SASL",
    "إيه_إم_كيو_بي_ساسل_SASL_بدء": "amqp.sasl.SASL.start",
    "إيه_إم_كيو_بي_ساسل_امقبلين": "amqp.sasl.AMQPLAIN",
    "إيه_إم_كيو_بي_ساسل_امقبلين_بدء": "amqp.sasl.AMQPLAIN.start",
    "إيه_إم_كيو_بي_ساسل_يكستيرنال": "amqp.sasl.EXTERNAL",
    "إيه_إم_كيو_بي_ساسل_يكستيرنال_بدء": "amqp.sasl.EXTERNAL.start",
    "إيه_إم_كيو_بي_سبيك_باسيك": "amqp.spec.Basic",
    "إيه_إم_كيو_بي_سبيك_تشانيل": "amqp.spec.Channel",
    "إيه_إم_كيو_بي_سبيك_تكس": "amqp.spec.Tx",
    "إيه_إم_كيو_بي_سبيك_كونفيرم": "amqp.spec.Confirm",
    "إيه_إم_كيو_بي_سبيك_كونيكتيون": "amqp.spec.Connection",
    "إيه_إم_كيو_بي_سبيك_كويوي": "amqp.spec.Queue",
    "إيه_إم_كيو_بي_سبيك_ميثود": "amqp.spec.method",
    "إيه_إم_كيو_بي_سبيك_ميثود_ت": "amqp.spec.method_t",
    "إيه_إم_كيو_بي_سبيك_يكستشانج": "amqp.spec.Exchange",
    "إيه_إم_كيو_بي_سيرياليزاتيون_جينيريك_كونتينت": "amqp.serialization.GenericContent",
    "إيه_إم_كيو_بي_سيرياليزاتيون_جينيريك_كونتينت_ينباوند_بودي": "amqp.serialization.GenericContent.inbound_body",
    "إيه_إم_كيو_بي_سيرياليزاتيون_جينيريك_كونتينت_ينباوند_هيدير": "amqp.serialization.GenericContent.inbound_header",
    "إيه_إم_كيو_بي_سيرياليزاتيون_دومبس": "amqp.serialization.dumps",
    "إيه_إم_كيو_بي_سيرياليزاتيون_ديكود_بروبيرتيس_باسيك": "amqp.serialization.decode_properties_basic",
    "إيه_إم_كيو_بي_سيرياليزاتيون_لودس": "amqp.serialization.loads",
    "إيه_إم_كيو_بي_فيرسيون_معلومات_ت": "amqp.version_info_t",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون": "amqp.connection.Connection",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_أغلق": "amqp.connection.Connection.close",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_بلوكينج_اقرأ": "amqp.connection.Connection.blocking_read",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_ترانسبورت": "amqp.connection.Connection.Transport",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_تشانيل": "amqp.connection.Connection.channel",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_ثين": "amqp.connection.Connection.then",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_درين_يفينتس": "amqp.connection.Connection.drain_events",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_سيند_هيرتبيت": "amqp.connection.Connection.send_heartbeat",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_عند_ينباوند_ميثود": "amqp.connection.Connection.on_inbound_method",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_كوليكت": "amqp.connection.Connection.collect",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_كونيكت": "amqp.connection.Connection.connect",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_هيرتبيت_تيك": "amqp.connection.Connection.heartbeat_tick",
    "إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_يس_اليف": "amqp.connection.Connection.is_alive",
    "إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل": "amqp.abstract_channel.AbstractChannel",
    "إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل_أغلق": "amqp.abstract_channel.AbstractChannel.close",
    "إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل_انتظار": "amqp.abstract_channel.AbstractChannel.wait",
    "إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل_ديسباتش_ميثود": "amqp.abstract_channel.AbstractChannel.dispatch_method",
    "إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل_سيند_ميثود": "amqp.abstract_channel.AbstractChannel.send_method",
    "إيه_إم_كيو_بي_ميثود_فرامينج_بوفير": "amqp.method_framing.Buffer",
    "إيه_إم_كيو_بي_ميثود_فرامينج_فرام_هاندلير": "amqp.method_framing.frame_handler",
    "إيه_إم_كيو_بي_ميثود_فرامينج_فرام_وريتير": "amqp.method_framing.frame_writer",
    "إيه_إم_كيو_بي_وتيلس_بايتات_إلى_نص": "amqp.utils.bytes_to_str",
    "إيه_إم_كيو_بي_وتيلس_جلب_لوجير": "amqp.utils.get_logger",
    "إيه_إم_كيو_بي_وتيلس_ضبط_كلويكسيك": "amqp.utils.set_cloexec",
    "إيه_إم_كيو_بي_وتيلس_كورو": "amqp.utils.coro",
    "إيه_إم_كيو_بي_وتيلس_نص_إلى_بايتات": "amqp.utils.str_to_bytes",
    "إيه_إم_كيو_بي_يكسيبتيونس_AMQP_خطأ": "amqp.exceptions.AMQPError",
    "إيه_إم_كيو_بي_يكسيبتيونس_AMQP_ديبريكاتيون_وارنينج": "amqp.exceptions.AMQPDeprecationWarning",
    "إيه_إم_كيو_بي_يكسيبتيونس_AMQP_نوت_يمبليمينتيد_خطأ": "amqp.exceptions.AMQPNotImplementedError",
    "إيه_إم_كيو_بي_يكسيبتيونس_اكسيس_ريفوسيد": "amqp.exceptions.AccessRefused",
    "إيه_إم_كيو_بي_يكسيبتيونس_بريكونديتيون_فيليد": "amqp.exceptions.PreconditionFailed",
    "إيه_إم_كيو_بي_يكسيبتيونس_بلوكيد": "amqp.exceptions.Blocked",
    "إيه_إم_كيو_بي_يكسيبتيونس_تشانيل_خطأ": "amqp.exceptions.ChannelError",
    "إيه_إم_كيو_بي_يكسيبتيونس_تشانيل_نوت_افتح": "amqp.exceptions.ChannelNotOpen",
    "إيه_إم_كيو_بي_يكسيبتيونس_خطأ_فور_كود": "amqp.exceptions.error_for_code",
    "إيه_إم_كيو_بي_يكسيبتيونس_ريساورك_خطأ": "amqp.exceptions.ResourceError",
    "إيه_إم_كيو_بي_يكسيبتيونس_ريساورك_لوكيد": "amqp.exceptions.ResourceLocked",
    "إيه_إم_كيو_بي_يكسيبتيونس_ريكوفيرابل_تشانيل_خطأ": "amqp.exceptions.RecoverableChannelError",
    "إيه_إم_كيو_بي_يكسيبتيونس_ريكوفيرابل_كونيكتيون_خطأ": "amqp.exceptions.RecoverableConnectionError",
    "إيه_إم_كيو_بي_يكسيبتيونس_فرام_خطأ": "amqp.exceptions.FrameError",
    "إيه_إم_كيو_بي_يكسيبتيونس_فرام_سينتاكس_خطأ": "amqp.exceptions.FrameSyntaxError",
    "إيه_إم_كيو_بي_يكسيبتيونس_كونتينت_تو_لارج": "amqp.exceptions.ContentTooLarge",
    "إيه_إم_كيو_بي_يكسيبتيونس_كونسومير_كانسيليد": "amqp.exceptions.ConsumerCancelled",
    "إيه_إم_كيو_بي_يكسيبتيونس_كونيكتيون_خطأ": "amqp.exceptions.ConnectionError",
    "إيه_إم_كيو_بي_يكسيبتيونس_كونيكتيون_فورسيد": "amqp.exceptions.ConnectionForced",
    "إيه_إم_كيو_بي_يكسيبتيونس_ميساج_ناكيد": "amqp.exceptions.MessageNacked",
    "إيه_إم_كيو_بي_يكسيبتيونس_نو_كونسوميرس": "amqp.exceptions.NoConsumers",
    "إيه_إم_كيو_بي_يكسيبتيونس_نوت_الويد": "amqp.exceptions.NotAllowed",
    "إيه_إم_كيو_بي_يكسيبتيونس_نوت_فاوند": "amqp.exceptions.NotFound",
    "إيه_إم_كيو_بي_يكسيبتيونس_ونيكسبيكتيد_فرام": "amqp.exceptions.UnexpectedFrame",
    "إيه_إم_كيو_بي_يكسيبتيونس_يريكوفيرابل_تشانيل_خطأ": "amqp.exceptions.IrrecoverableChannelError",
    "إيه_إم_كيو_بي_يكسيبتيونس_يريكوفيرابل_كونيكتيون_خطأ": "amqp.exceptions.IrrecoverableConnectionError",
    "إيه_إم_كيو_بي_يكسيبتيونس_ينتيرنال_خطأ": "amqp.exceptions.InternalError",
    "إيه_إم_كيو_بي_يكسيبتيونس_ينفاليد_كوماند": "amqp.exceptions.InvalidCommand",
    "إيه_إم_كيو_بي_يكسيبتيونس_ينفاليد_مسار": "amqp.exceptions.InvalidPath",
}

AMQP_CONSTS = {
    "إيه_إم_كيو_بي_باسيك_ميساج_ميساج_CLASS_ID": "amqp.basic_message.Message.CLASS_ID",
    "إيه_إم_كيو_بي_بلاتفورم_SOL_TCP": "amqp.platform.SOL_TCP",
    "إيه_إم_كيو_بي_ترانسبورت_AMQP_PORT": "amqp.transport.AMQP_PORT",
    "إيه_إم_كيو_بي_ترانسبورت_AMQP_بروتوكول_هيدير": "amqp.transport.AMQP_PROTOCOL_HEADER",
    "إيه_إم_كيو_بي_ترانسبورت_EMPTY_بوفير": "amqp.transport.EMPTY_BUFFER",
    "إيه_إم_كيو_بي_ترانسبورت_SOL_TCP": "amqp.transport.SOL_TCP",
    "إيه_إم_كيو_بي_ترانسبورت_سيجنيد_INT_MAX": "amqp.transport.SIGNED_INT_MAX",
    "إيه_إم_كيو_بي_تشانيل_ريجيكتيد_ميساج_ويثاوت_رد_نداء": "amqp.channel.REJECTED_MESSAGE_WITHOUT_CALLBACK",
    "إيه_إم_كيو_بي_سبيك_باسيك_CLASS_ID": "amqp.spec.Basic.CLASS_ID",
    "إيه_إم_كيو_بي_سبيك_تشانيل_CLASS_ID": "amqp.spec.Channel.CLASS_ID",
    "إيه_إم_كيو_بي_سبيك_تكس_CLASS_ID": "amqp.spec.Tx.CLASS_ID",
    "إيه_إم_كيو_بي_سبيك_كونفيرم_CLASS_ID": "amqp.spec.Confirm.CLASS_ID",
    "إيه_إم_كيو_بي_سبيك_كونيكتيون_CLASS_ID": "amqp.spec.Connection.CLASS_ID",
    "إيه_إم_كيو_بي_سبيك_كويوي_CLASS_ID": "amqp.spec.Queue.CLASS_ID",
    "إيه_إم_كيو_بي_سبيك_يكستشانج_CLASS_ID": "amqp.spec.Exchange.CLASS_ID",
    "إيه_إم_كيو_بي_سيرياليزاتيون_يليجال_TABLE_TYPE": "amqp.serialization.ILLEGAL_TABLE_TYPE",
    "إيه_إم_كيو_بي_سيرياليزاتيون_يليجال_TABLE_TYPE_WITH_KEY": "amqp.serialization.ILLEGAL_TABLE_TYPE_WITH_KEY",
    "إيه_إم_كيو_بي_سيرياليزاتيون_يليجال_TABLE_TYPE_WITH_VALUE": "amqp.serialization.ILLEGAL_TABLE_TYPE_WITH_VALUE",
    "إيه_إم_كيو_بي_كونيكتيون_START_DEBUG_FMT": "amqp.connection.START_DEBUG_FMT",
    "إيه_إم_كيو_بي_كونيكتيون_W_FORCE_كونيكت": "amqp.connection.W_FORCE_CONNECT",
    "إيه_إم_كيو_بي_مجرد_تشانيل_يجنوريد_ميثود_دورينج_تشانيل_CLOSE": "amqp.abstract_channel.IGNORED_METHOD_DURING_CHANNEL_CLOSE",
    "إيه_إم_كيو_بي_ميثود_فرامينج_FRAME_وفيرهيد": "amqp.method_framing.FRAME_OVERHEAD",
}

IMPORT_MODULES = ['amqp', 'amqp.abstract_channel', 'amqp.basic_message', 'amqp.channel', 'amqp.connection', 'amqp.exceptions', 'amqp.method_framing', 'amqp.platform', 'amqp.protocol', 'amqp.sasl', 'amqp.serialization', 'amqp.spec', 'amqp.transport', 'amqp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:amqp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AMQP_HELP = [
    "# amqp - بروتوكول AMQP",
]

_AMQP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _amqp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AMQP_CONSTS:
        return AMQP_CONSTS[word]
    if word in AMQP_FUNCS:
        return AMQP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AMQP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AMQP_TOKEN.sub(_amqp_replace, text)
