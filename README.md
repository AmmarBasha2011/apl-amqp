# مكتبة amqp للغة APL

بروتوكول AMQP. كلمات عربية للغة APL تلف حزمة Python الحقيقية `amqp`.

## التثبيت

```
عمار مكتبة تحميل amqp
```

أو من داخل مشروعك:

```apl
استورد amqp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `amqp`، فلازم تكون متسطبة:

```
pip install amqp
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 118، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إيه_إم_كيو_بي_باسيك_ميساج_ميساج` | `amqp.basic_message.Message` | دالة |
| `إيه_إم_كيو_بي_بروتوكول_باسيك_ريتورن_ت` | `amqp.protocol.basic_return_t` | دالة |
| `إيه_إم_كيو_بي_بروتوكول_كويوي_ديكلار_وك_ت` | `amqp.protocol.queue_declare_ok_t` | دالة |
| `إيه_إم_كيو_بي_ترانسبورت_SSL_ترانسبورت` | `amqp.transport.SSLTransport` | دالة |
| `إيه_إم_كيو_بي_ترانسبورت_TCP_ترانسبورت` | `amqp.transport.TCPTransport` | دالة |
| `إيه_إم_كيو_بي_ترانسبورت_إلى_هوست_بورت` | `amqp.transport.to_host_port` | دالة |
| `إيه_إم_كيو_بي_ترانسبورت_ترانسبورت` | `amqp.transport.Transport` | دالة |
| `إيه_إم_كيو_بي_تشانيل_V_ديبريكاتيون_وارنينج` | `amqp.channel.VDeprecationWarning` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل` | `amqp.channel.Channel` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_أغلق` | `amqp.channel.Channel.close` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_افتح` | `amqp.channel.Channel.open` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_استهلك` | `amqp.channel.Channel.basic_consume` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_اك` | `amqp.channel.Channel.basic_ack` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_بوبليش` | `amqp.channel.Channel.basic_publish` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_بوبليش_كونفيرم` | `amqp.channel.Channel.basic_publish_confirm` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_جلب` | `amqp.channel.Channel.basic_get` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_ريجيكت` | `amqp.channel.Channel.basic_reject` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_ريكوفير` | `amqp.channel.Channel.basic_recover` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_ريكوفير_اسينك` | `amqp.channel.Channel.basic_recover_async` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_قوس` | `amqp.channel.Channel.basic_qos` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_باسيك_كانسيل` | `amqp.channel.Channel.basic_cancel` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_تكس_رولباك` | `amqp.channel.Channel.tx_rollback` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_تكس_سيليكت` | `amqp.channel.Channel.tx_select` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_تكس_كوميت` | `amqp.channel.Channel.tx_commit` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_ثين` | `amqp.channel.Channel.then` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_فلو` | `amqp.channel.Channel.flow` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_كوليكت` | `amqp.channel.Channel.collect` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_كونفيرم_سيليكت` | `amqp.channel.Channel.confirm_select` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_احذف` | `amqp.channel.Channel.queue_delete` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_بورج` | `amqp.channel.Channel.queue_purge` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_بيند` | `amqp.channel.Channel.queue_bind` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_ديكلار` | `amqp.channel.Channel.queue_declare` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_كويوي_ونبيند` | `amqp.channel.Channel.queue_unbind` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_يكستشانج_احذف` | `amqp.channel.Channel.exchange_delete` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_يكستشانج_بيند` | `amqp.channel.Channel.exchange_bind` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_يكستشانج_ديكلار` | `amqp.channel.Channel.exchange_declare` | دالة |
| `إيه_إم_كيو_بي_تشانيل_تشانيل_يكستشانج_ونبيند` | `amqp.channel.Channel.exchange_unbind` | دالة |
| `إيه_إم_كيو_بي_ساسل_PLAIN` | `amqp.sasl.PLAIN` | دالة |
| `إيه_إم_كيو_بي_ساسل_PLAIN_بدء` | `amqp.sasl.PLAIN.start` | دالة |
| `إيه_إم_كيو_بي_ساسل_RAW` | `amqp.sasl.RAW` | دالة |
| `إيه_إم_كيو_بي_ساسل_RAW_بدء` | `amqp.sasl.RAW.start` | دالة |
| `إيه_إم_كيو_بي_ساسل_SASL` | `amqp.sasl.SASL` | دالة |
| `إيه_إم_كيو_بي_ساسل_SASL_بدء` | `amqp.sasl.SASL.start` | دالة |
| `إيه_إم_كيو_بي_ساسل_امقبلين` | `amqp.sasl.AMQPLAIN` | دالة |
| `إيه_إم_كيو_بي_ساسل_امقبلين_بدء` | `amqp.sasl.AMQPLAIN.start` | دالة |
| `إيه_إم_كيو_بي_ساسل_يكستيرنال` | `amqp.sasl.EXTERNAL` | دالة |
| `إيه_إم_كيو_بي_ساسل_يكستيرنال_بدء` | `amqp.sasl.EXTERNAL.start` | دالة |
| `إيه_إم_كيو_بي_سبيك_باسيك` | `amqp.spec.Basic` | دالة |
| `إيه_إم_كيو_بي_سبيك_تشانيل` | `amqp.spec.Channel` | دالة |
| `إيه_إم_كيو_بي_سبيك_تكس` | `amqp.spec.Tx` | دالة |
| `إيه_إم_كيو_بي_سبيك_كونفيرم` | `amqp.spec.Confirm` | دالة |
| `إيه_إم_كيو_بي_سبيك_كونيكتيون` | `amqp.spec.Connection` | دالة |
| `إيه_إم_كيو_بي_سبيك_كويوي` | `amqp.spec.Queue` | دالة |
| `إيه_إم_كيو_بي_سبيك_ميثود` | `amqp.spec.method` | دالة |
| `إيه_إم_كيو_بي_سبيك_ميثود_ت` | `amqp.spec.method_t` | دالة |
| `إيه_إم_كيو_بي_سبيك_يكستشانج` | `amqp.spec.Exchange` | دالة |
| `إيه_إم_كيو_بي_سيرياليزاتيون_جينيريك_كونتينت` | `amqp.serialization.GenericContent` | دالة |
| `إيه_إم_كيو_بي_سيرياليزاتيون_جينيريك_كونتينت_ينباوند_بودي` | `amqp.serialization.GenericContent.inbound_body` | دالة |
| `إيه_إم_كيو_بي_سيرياليزاتيون_جينيريك_كونتينت_ينباوند_هيدير` | `amqp.serialization.GenericContent.inbound_header` | دالة |
| `إيه_إم_كيو_بي_سيرياليزاتيون_دومبس` | `amqp.serialization.dumps` | دالة |
| `إيه_إم_كيو_بي_سيرياليزاتيون_ديكود_بروبيرتيس_باسيك` | `amqp.serialization.decode_properties_basic` | دالة |
| `إيه_إم_كيو_بي_سيرياليزاتيون_لودس` | `amqp.serialization.loads` | دالة |
| `إيه_إم_كيو_بي_فيرسيون_معلومات_ت` | `amqp.version_info_t` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون` | `amqp.connection.Connection` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_أغلق` | `amqp.connection.Connection.close` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_بلوكينج_اقرأ` | `amqp.connection.Connection.blocking_read` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_ترانسبورت` | `amqp.connection.Connection.Transport` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_تشانيل` | `amqp.connection.Connection.channel` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_ثين` | `amqp.connection.Connection.then` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_درين_يفينتس` | `amqp.connection.Connection.drain_events` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_سيند_هيرتبيت` | `amqp.connection.Connection.send_heartbeat` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_عند_ينباوند_ميثود` | `amqp.connection.Connection.on_inbound_method` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_كوليكت` | `amqp.connection.Connection.collect` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_كونيكت` | `amqp.connection.Connection.connect` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_هيرتبيت_تيك` | `amqp.connection.Connection.heartbeat_tick` | دالة |
| `إيه_إم_كيو_بي_كونيكتيون_كونيكتيون_يس_اليف` | `amqp.connection.Connection.is_alive` | دالة |
| `إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل` | `amqp.abstract_channel.AbstractChannel` | دالة |
| `إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل_أغلق` | `amqp.abstract_channel.AbstractChannel.close` | دالة |
| `إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل_انتظار` | `amqp.abstract_channel.AbstractChannel.wait` | دالة |
| `إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل_ديسباتش_ميثود` | `amqp.abstract_channel.AbstractChannel.dispatch_method` | دالة |
| `إيه_إم_كيو_بي_مجرد_تشانيل_مجرد_تشانيل_سيند_ميثود` | `amqp.abstract_channel.AbstractChannel.send_method` | دالة |
| `إيه_إم_كيو_بي_ميثود_فرامينج_بوفير` | `amqp.method_framing.Buffer` | دالة |
| `إيه_إم_كيو_بي_ميثود_فرامينج_فرام_هاندلير` | `amqp.method_framing.frame_handler` | دالة |
| `إيه_إم_كيو_بي_ميثود_فرامينج_فرام_وريتير` | `amqp.method_framing.frame_writer` | دالة |
| `إيه_إم_كيو_بي_وتيلس_بايتات_إلى_نص` | `amqp.utils.bytes_to_str` | دالة |
| `إيه_إم_كيو_بي_وتيلس_جلب_لوجير` | `amqp.utils.get_logger` | دالة |
| `إيه_إم_كيو_بي_وتيلس_ضبط_كلويكسيك` | `amqp.utils.set_cloexec` | دالة |
| `إيه_إم_كيو_بي_وتيلس_كورو` | `amqp.utils.coro` | دالة |
| `إيه_إم_كيو_بي_وتيلس_نص_إلى_بايتات` | `amqp.utils.str_to_bytes` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_AMQP_خطأ` | `amqp.exceptions.AMQPError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_AMQP_ديبريكاتيون_وارنينج` | `amqp.exceptions.AMQPDeprecationWarning` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_AMQP_نوت_يمبليمينتيد_خطأ` | `amqp.exceptions.AMQPNotImplementedError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_اكسيس_ريفوسيد` | `amqp.exceptions.AccessRefused` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_بريكونديتيون_فيليد` | `amqp.exceptions.PreconditionFailed` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_بلوكيد` | `amqp.exceptions.Blocked` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_تشانيل_خطأ` | `amqp.exceptions.ChannelError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_تشانيل_نوت_افتح` | `amqp.exceptions.ChannelNotOpen` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_خطأ_فور_كود` | `amqp.exceptions.error_for_code` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ريساورك_خطأ` | `amqp.exceptions.ResourceError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ريساورك_لوكيد` | `amqp.exceptions.ResourceLocked` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ريكوفيرابل_تشانيل_خطأ` | `amqp.exceptions.RecoverableChannelError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ريكوفيرابل_كونيكتيون_خطأ` | `amqp.exceptions.RecoverableConnectionError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_فرام_خطأ` | `amqp.exceptions.FrameError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_فرام_سينتاكس_خطأ` | `amqp.exceptions.FrameSyntaxError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_كونتينت_تو_لارج` | `amqp.exceptions.ContentTooLarge` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_كونسومير_كانسيليد` | `amqp.exceptions.ConsumerCancelled` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_كونيكتيون_خطأ` | `amqp.exceptions.ConnectionError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_كونيكتيون_فورسيد` | `amqp.exceptions.ConnectionForced` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ميساج_ناكيد` | `amqp.exceptions.MessageNacked` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_نو_كونسوميرس` | `amqp.exceptions.NoConsumers` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_نوت_الويد` | `amqp.exceptions.NotAllowed` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_نوت_فاوند` | `amqp.exceptions.NotFound` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ونيكسبيكتيد_فرام` | `amqp.exceptions.UnexpectedFrame` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_يريكوفيرابل_تشانيل_خطأ` | `amqp.exceptions.IrrecoverableChannelError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_يريكوفيرابل_كونيكتيون_خطأ` | `amqp.exceptions.IrrecoverableConnectionError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ينتيرنال_خطأ` | `amqp.exceptions.InternalError` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ينفاليد_كوماند` | `amqp.exceptions.InvalidCommand` | دالة |
| `إيه_إم_كيو_بي_يكسيبتيونس_ينفاليد_مسار` | `amqp.exceptions.InvalidPath` | دالة |
| `إيه_إم_كيو_بي_باسيك_ميساج_ميساج_CLASS_ID` | `amqp.basic_message.Message.CLASS_ID` | ثابت |
| `إيه_إم_كيو_بي_بلاتفورم_SOL_TCP` | `amqp.platform.SOL_TCP` | ثابت |
| `إيه_إم_كيو_بي_ترانسبورت_AMQP_PORT` | `amqp.transport.AMQP_PORT` | ثابت |
| `إيه_إم_كيو_بي_ترانسبورت_AMQP_بروتوكول_هيدير` | `amqp.transport.AMQP_PROTOCOL_HEADER` | ثابت |
| `إيه_إم_كيو_بي_ترانسبورت_EMPTY_بوفير` | `amqp.transport.EMPTY_BUFFER` | ثابت |
| `إيه_إم_كيو_بي_ترانسبورت_SOL_TCP` | `amqp.transport.SOL_TCP` | ثابت |
| `إيه_إم_كيو_بي_ترانسبورت_سيجنيد_INT_MAX` | `amqp.transport.SIGNED_INT_MAX` | ثابت |
| `إيه_إم_كيو_بي_تشانيل_ريجيكتيد_ميساج_ويثاوت_رد_نداء` | `amqp.channel.REJECTED_MESSAGE_WITHOUT_CALLBACK` | ثابت |
| `إيه_إم_كيو_بي_سبيك_باسيك_CLASS_ID` | `amqp.spec.Basic.CLASS_ID` | ثابت |
| `إيه_إم_كيو_بي_سبيك_تشانيل_CLASS_ID` | `amqp.spec.Channel.CLASS_ID` | ثابت |
| `إيه_إم_كيو_بي_سبيك_تكس_CLASS_ID` | `amqp.spec.Tx.CLASS_ID` | ثابت |
| `إيه_إم_كيو_بي_سبيك_كونفيرم_CLASS_ID` | `amqp.spec.Confirm.CLASS_ID` | ثابت |
| `إيه_إم_كيو_بي_سبيك_كونيكتيون_CLASS_ID` | `amqp.spec.Connection.CLASS_ID` | ثابت |
| `إيه_إم_كيو_بي_سبيك_كويوي_CLASS_ID` | `amqp.spec.Queue.CLASS_ID` | ثابت |
| `إيه_إم_كيو_بي_سبيك_يكستشانج_CLASS_ID` | `amqp.spec.Exchange.CLASS_ID` | ثابت |
| `إيه_إم_كيو_بي_سيرياليزاتيون_يليجال_TABLE_TYPE` | `amqp.serialization.ILLEGAL_TABLE_TYPE` | ثابت |
| `إيه_إم_كيو_بي_سيرياليزاتيون_يليجال_TABLE_TYPE_WITH_KEY` | `amqp.serialization.ILLEGAL_TABLE_TYPE_WITH_KEY` | ثابت |
| `إيه_إم_كيو_بي_سيرياليزاتيون_يليجال_TABLE_TYPE_WITH_VALUE` | `amqp.serialization.ILLEGAL_TABLE_TYPE_WITH_VALUE` | ثابت |
| `إيه_إم_كيو_بي_كونيكتيون_START_DEBUG_FMT` | `amqp.connection.START_DEBUG_FMT` | ثابت |
| `إيه_إم_كيو_بي_كونيكتيون_W_FORCE_كونيكت` | `amqp.connection.W_FORCE_CONNECT` | ثابت |
| `إيه_إم_كيو_بي_مجرد_تشانيل_يجنوريد_ميثود_دورينج_تشانيل_CLOSE` | `amqp.abstract_channel.IGNORED_METHOD_DURING_CHANNEL_CLOSE` | ثابت |
| `إيه_إم_كيو_بي_ميثود_فرامينج_FRAME_وفيرهيد` | `amqp.method_framing.FRAME_OVERHEAD` | ثابت |
