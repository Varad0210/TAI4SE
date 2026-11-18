# django__django-11742 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `django/db/models/fields/__init__.py` |
| Gold in BM25 view | ✅ #1 of 46 files |
| View tokens | 1954 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `django/db/models/fields/__init__.py` |
| SWE-agent `none` | ✅ | submitted | 9 | `django/db/models/fields/__init__.py` |
| SWE-agent `mask` | ✅ | submitted | 12 | `django/db/models/fields/__init__.py` |
| SWE-agent `custom` | ✅ | submitted | 7 | `django/db/models/fields/__init__.py` |

## Issue

```text
Add check to ensure max_length fits longest choice.
Description
	
There is currently no check to ensure that Field.max_length is large enough to fit the longest value in Field.choices.
This would be very helpful as often this mistake is not noticed until an attempt is made to save a record with those values that are too long.

```

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/db/models/fields/__init__.py  ◀ GOLD
  L2013 TextField.formfield(self, **kwargs)  ◀ GOLD
  L998 CharField.formfield(self, **kwargs)  ◀ GOLD
  L1693 IntegerField._check_max_length_warning(self)  ◀ GOLD
  L960 CharField._check_max_length_attribute(self, **kwargs)  ◀ GOLD
  L1556 EmailField.__init__(self, *args, **kwargs)  ◀ GOLD
  L2183 BinaryField.__init__(self, *args, **kwargs)  ◀ GOLD
  L1962 SlugField.__init__(self, *args, max_length=50, db_index=True, allow_unicode=False, **kwargs)  ◀ GOLD
  L2164 URLField.deconstruct(self)  ◀ GOLD
  L1968 SlugField.deconstruct(self)  ◀ GOLD
  L981 CharField.cast_db_type(self, connection)  ◀ GOLD
  L1846 GenericIPAddressField.deconstruct(self)  ◀ GOLD
  L1561 EmailField.deconstruct(self)  ◀ GOLD
  L400 Field.deconstruct(self)  ◀ GOLD
  L1603 FilePathField.deconstruct(self)  ◀ GOLD
  L950 CharField.__init__(self, *args, **kwargs)  ◀ GOLD
  L135 Field.__init__(self, verbose_name=None, name=None, primary_key=False, max_length=None, unique=False, blank=False, null=False, db_index=False, rel=None, default=NOT_PROVIDED, editable=True, serialize=True, unique_for_date=None, unique_for_month=None, unique_for_year=None, choices=None, help_text='', db_column=None, db_tablespace=None, auto_created=False, validators=(), error_messages=None)  ◀ GOLD
  L858 Field.formfield(self, form_class=None, choices_form_class=None, **kwargs)  ◀ GOLD
  L2254 UUIDField.deconstruct(self)  ◀ GOLD
  L1794 IPAddressField.__init__(self, *args, **kwargs)  ◀ GOLD
  L1798 IPAddressField.deconstruct(self)  ◀ GOLD
  L728 Field.contribute_to_class(self, cls, name, private_only=False)  ◀ GOLD
  L809 Field.get_choices(self, include_blank=True, blank_choice=BLANK_CHOICE_DASH, limit_choices_to=None, ordering=())  ◀ GOLD
  L2250 UUIDField.__init__(self, verbose_name=None, **kwargs)  ◀ GOLD
  L1687 IntegerField.check(self, **kwargs)  ◀ GOLD
  L954 CharField.check(self, **kwargs)  ◀ GOLD
  L2160 URLField.__init__(self, verbose_name=None, name=None, **kwargs)  ◀ GOLD
[#2] django/core/files/storage.py
  L71 Storage.get_available_name(self, name, max_length=None)
  L38 Storage.save(self, name, content, max_length=None)
[#3] django/contrib/postgres/forms/array.py
  L19 SimpleArrayField.__init__(self, base_field, *, delimiter=',', max_length=None, min_length=None, **kwargs)
[#4] django/forms/fields.py
  L209 CharField.__init__(self, *, max_length=None, min_length=None, strip=True, empty_value='', **kwargs)
  L547 FileField.to_python(self, data)
  L231 CharField.widget_attrs(self, widget)
  L542 FileField.__init__(self, *, max_length=None, allow_empty_file=False, **kwargs)
  L333 DecimalField.to_python(self, value)
  L806 ChoiceField.valid_value(self, value)
  L896 TypedMultipleChoiceField._coerce(self, value)
[#5] django/db/backends/base/schema.py
  L902 BaseDatabaseSchemaEditor._create_index_name(self, table_name, column_names, suffix='')
[#6] django/db/backends/mysql/validation.py
  L29 DatabaseValidation.check_field_type(self, field, field_type)
[#7] django/db/models/base.py
  L1746 Model._check_long_column_names(cls)
  L659 Model.save(self, force_insert=False, force_update=False, using=None, update_fields=None)
  L1058 Model._perform_unique_checks(self, unique_checks)
  L1573 Model._check_indexes(cls)
[#8] django/db/models/fields/files.py
  L85 FieldFile.save(self, name, content, save=True)
  L265 FileField.deconstruct(self)
  L319 FileField.formfield(self, **kwargs)
  L309 FileField.save_form_data(self, instance, data)
  L150 FileDescriptor.__get__(self, instance, cls=None)
  L223 FileField.__init__(self, verbose_name=None, name=None, upload_to='', storage=None, **kwargs)
[#9] django/core/files/uploadhandler.py
  L156 MemoryFileUploadHandler.handle_raw_input(self, input_data, META, content_length, boundary, encoding=None)
[#10] django/contrib/gis/utils/layermapping.py
  L343 LayerMapping.verify_ogr_field(self, ogr_field, model_field)
[#11] django/core/management/commands/inspectdb.py
  L232 Command.get_field_type(self, connection, table_name, row)
[#12] django/test/testcases.py
  L716 SimpleTestCase.assertFieldOutput(self, fieldclass, valid, invalid, field_args=None, field_kwargs=None, empty_value='')
[#13] django/contrib/auth/checks.py
  L97 check_models_permissions(app_configs=None, **kwargs)
  L11 check_user_model(app_configs=None, **kwargs)
[#14] django/db/models/indexes.py
  L82 Index.set_name_with_model(self, model)
[#15] django/contrib/auth/forms.py
  L183 AuthenticationForm.__init__(self, request=None, *args, **kwargs)
[#16] django/forms/models.py
  L1221 ModelChoiceField._get_choices(self)
  L1109 InlineForeignKeyField.clean(self, value)
[#17] django/db/models/sql/query.py
  L640 Query.deferred_to_data(self, target, callback)
  L2223 Query.is_nullable(self, field)
  L2034 Query.get_loaded_field_names(self)
  L1685 Query.split_exclude(self, filter_expr, can_reuse, names_with_path)
  L1103 Query.check_related_objects(self, field, value, opts)
[#18] django/db/backends/postgresql/operations.py
  L212 DatabaseOperations.max_name_length(self)
[#19] django/db/migrations/recorder.py
  L25 MigrationRecorder.Migration(cls)
[#20] django/db/models/query_utils.py
  L270 check_rel_lookup_compatibility(model, target_opts, field)
[#21] django/urls/resolvers.py
  L122 CheckURLMixin._check_pattern_startswith_slash(self)
[#22] django/contrib/messages/storage/cookie.py
  L94 CookieStorage._store(self, messages, response, remove_oldest=True, *args, **kwargs)
[#23] django/http/multipartparser.py
  L104 MultiPartParser.parse(self)
[#24] django/core/cache/backends/base.py
  L238 BaseCache.validate_key(self, key)
[#25] django/template/defaulttags.py
  L1405 widthratio(parser, token)
  L1154 regroup(parser, token)
[#26] django/db/backends/sqlite3/operations.py
  L191 DatabaseOperations._references_graph(self)
[#27] django/db/backends/base/operations.py
  L275 BaseDatabaseOperations.max_name_length(self)
[#28] django/utils/text.py
  L80 Truncator.chars(self, num, truncate=None, html=False)
[#29] django/db/backends/oracle/operations.py
  L381 DatabaseOperations._foreign_key_constraints(self)
[#30] django/db/models/fields/related.py
  L401 RelatedField.formfield(self, **kwargs)
  L738 ForeignObject.contribute_to_related_class(self, cls, related)
[#31] django/db/models/query.py
  L1127 QuerySet.only(self, *fields)
[#32] django/db/backends/mysql/introspection.py
  L62 DatabaseIntrospection.get_table_description(self, cursor, table_name)
[#33] django/utils/http.py
  L206 base36_to_int(s)
  L413 limited_parse_qsl(qs, keep_blank_values=False, encoding='utf-8', errors='replace', fields_limit=None)
[#34] django/apps/config.py
  L82 AppConfig.create(cls, entry)
[#35] django/contrib/admin/options.py
  L368 BaseModelAdmin.lookup_allowed(self, lookup, value)
[#36] django/contrib/admin/checks.py
  L1058 InlineModelAdminChecks._check_max_num(self, obj)
  L859 ModelAdminChecks._check_list_max_show_all(self, obj)
  L424 BaseModelAdminChecks._check_radio_fields_key(self, obj, field_name, label)
[#37] django/db/models/fields/related_descriptors.py
  L779 ManyToManyDescriptor.through(self)
[#38] django/db/migrations/executor.py
  L82 MigrationExecutor.migrate(self, targets, plan=None, state=None, fake=False, fake_initial=False)
  L281 MigrationExecutor.check_replacements(self)
[#39] django/contrib/postgres/fields/array.py
  L188 ArrayField.formfield(self, **kwargs)
[#40] django/db/models/sql/subqueries.py
  L131 UpdateQuery.add_update_fields(self, values_seq)
[#41] django/db/models/sql/compiler.py
  L1164 SQLInsertCompiler.field_as_sql(self, field, val)
  L1196 SQLInsertCompiler.prepare_value(self, field, value)
[#42] django/contrib/postgres/indexes.py
  L14 PostgresIndex.max_name_length(self)
[#43] django/db/migrations/questioner.py
  L143 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
  L162 InteractiveMigrationQuestioner.ask_not_null_alteration(self, field_name, model_name)
[#44] django/utils/functional.py
  L347 SimpleLazyObject.__init__(self, func)
[#45] django/middleware/csrf.py
  L57 _unsalt_cipher_token(token)
[#46] django/core/management/commands/makemigrations.py
  L26 Command.add_arguments(self, parser)
```

## Pure 10k model response

```text
REASONING: The issue involves checking if `Field.max_length` is sufficient to hold the longest value in `Field.choices`. This requires modifying the `formfield` method in the `CharField` and `TextField` classes to include a check for the maximum length of the choices.

FILES:
django/db/models/fields/__init__.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Add check to ensure max_length fits longest choice.
Description
	
There is currently no check to ensure that Field.max_length is large enough to fit the longest value in Field.choices.
This would be very helpful as often this mistake is not noticed until an attempt is made to save a record with those values that are too long.

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
django/db/models/fields/__init__.py
  L2013 TextField.formfield(self, **kwargs)
  L998 CharField.formfield(self, **kwargs)
  L1693 IntegerField._check_max_length_warning(self)
  L960 CharField._check_max_length_attribute(self, **kwargs)
  L1556 EmailField.__init__(self, *args, **kwargs)
  L2183 BinaryField.__init__(self, *args, **kwargs)
  L1962 SlugField.__init__(self, *args, max_length=50, db_index=True, allow_unicode=False, **kwargs)
  L2164 URLField.deconstruct(self)
  L1968 SlugField.deconstruct(self)
  L981 CharField.cast_db_type(self, connection)
  L1846 GenericIPAddressField.deconstruct(self)
  L1561 EmailField.deconstruct(self)
  L400 Field.deconstruct(self)
  L1603 FilePathField.deconstruct(self)
  L950 CharField.__init__(self, *args, **kwargs)
  L135 Field.__init__(self, verbose_name=None, name=None, primary_key=False, max_length=None, unique=False, blank=False, null=False, db_index=False, rel=None, default=NOT_PROVIDED, editable=True, serialize=True, unique_for_date=None, unique_for_month=None, unique_for_year=None, choices=None, help_text='', db_column=None, db_tablespace=None, auto_created=False, validators=(), error_messages=None)
  L858 Field.formfield(self, form_class=None, choices_form_class=None, **kwargs)
  L2254 UUIDField.deconstruct(self)
  L1794 IPAddressField.__init__(self, *args, **kwargs)
  L1798 IPAddressField.deconstruct(self)
  L728 Field.contribute_to_class(self, cls, name, private_only=False)
  L809 Field.get_choices(self, include_blank=True, blank_choice=BLANK_CHOICE_DASH, limit_choices_to=None, ordering=())
  L2250 UUIDField.__init__(self, verbose_name=None, **kwargs)
  L1687 IntegerField.check(self, **kwargs)
  L954 CharField.check(self, **kwargs)
  L2160 URLField.__init__(self, verbose_name=None, name=None, **kwargs)
django/core/files/storage.py
  L71 Storage.get_available_name(self, name, max_length=None)
  L38 Storage.save(self, name, content, max_length=None)
django/contrib/postgres/forms/array.py
  L19 SimpleArrayField.__init__(self, base_field, *, delimiter=',', max_length=None, min_length=None, **kwargs)
django/forms/fields.py
  L209 CharField.__init__(self, *, max_length=None, min_length=None, strip=True, empty_value='', **kwargs)
  L547 FileField.to_python(self, data)
  L231 CharField.widget_attrs(self, widget)
  L542 FileField.__init__(self, *, max_length=None, allow_empty_file=False, **kwargs)
  L333 DecimalField.to_python(self, value)
  L806 ChoiceField.valid_value(self, value)
  L896 TypedMultipleChoiceField._coerce(self, value)
django/db/backends/base/schema.py
  L902 BaseDatabaseSchemaEditor._create_index_name(self, table_name, column_names, suffix='')
django/db/backends/mysql/validation.py
  L29 DatabaseValidation.check_field_type(self, field, field_type)
django/db/models/base.py
  L1746 Model._check_long_column_names(cls)
  L659 Model.save(self, force_insert=False, force_update=False, using=None, update_fields=None)
  L1058 Model._perform_unique_checks(self, unique_checks)
  L1573 Model._check_indexes(cls)
django/db/models/fields/files.py
  L85 FieldFile.save(self, name, content, save=True)
  L265 FileField.deconstruct(self)
  L319 FileField.formfield(self, **kwargs)
  L309 FileField.save_form_data(self, instance, data)
  L150 FileDescriptor.__get__(self, instance, cls=None)
  L223 FileField.__init__(self, verbose_name=None, name=None, upload_to='', storage=None, **kwargs)
django/core/files/uploadhandler.py
  L156 MemoryFileUploadHandler.handle_raw_input(self, input_data, META, content_length, boundary, encoding=None)
django/contrib/gis/utils/layermapping.py
  L343 LayerMapping.verify_ogr_field(self, ogr_field, model_field)
django/core/management/commands/inspectdb.py
  L232 Command.get_field_type(self, connection, table_name, row)
django/test/testcases.py
  L716 SimpleTestCase.assertFieldOutput(self, fieldclass, valid, invalid, field_args=None, field_kwargs=None, empty_value='')
django/contrib/auth/checks.py
  L97 check_models_permissions(app_configs=None, **kwargs)
  L11 check_user_model(app_configs=None, **kwargs)
django/db/models/indexes.py
  L82 Index.set_name_with_model(self, model)
django/contrib/auth/forms.py
  L183 AuthenticationForm.__init__(self, request=None, *args, **kwargs)
django/forms/models.py
  L1221 ModelChoiceField._get_choices(self)
  L1109 InlineForeignKeyField.clean(self, value)
django/db/models/sql/query.py
  L640 Query.deferred_to_data(self, target, callback)
  L2223 Query.is_nullable(self, field)
  L2034 Query.get_loaded_field_names(self)
  L1685 Query.split_exclude(self, filter_expr, can_reuse, names_with_path)
  L1103 Query.check_related_objects(self, field, value, opts)
django/db/backends/postgresql/operations.py
  L212 DatabaseOperations.max_name_length(self)
django/db/migrations/recorder.py
  L25 MigrationRecorder.Migration(cls)
django/db/models/query_utils.py
  L270 check_rel_lookup_compatibility(model, target_opts, field)
django/urls/resolvers.py
  L122 CheckURLMixin._check_pattern_startswith_slash(self)
django/contrib/messages/storage/cookie.py
  L94 CookieStorage._store(self, messages, response, remove_oldest=True, *args, **kwargs)
django/http/multipartparser.py
  L104 MultiPartParser.parse(self)
django/core/cache/backends/base.py
  L238 BaseCache.validate_key(self, key)
django/template/defaulttags.py
  L1405 widthratio(parser, token)
  L1154 regroup(parser, token)
django/db/backends/sqlite3/operations.py
  L191 DatabaseOperations._references_graph(self)
django/db/backends/base/operations.py
  L275 BaseDatabaseOperations.max_name_length(self)
django/utils/text.py
  L80 Truncator.chars(self, num, truncate=None, html=False)
django/db/backends/oracle/operations.py
  L381 DatabaseOperations._foreign_key_constraints(self)
django/db/models/fields/related.py
  L401 RelatedField.formfield(self, **kwargs)
  L738 ForeignObject.contribute_to_related_class(self, cls, related)
django/db/models/query.py
  L1127 QuerySet.only(self, *fields)
django/db/backends/mysql/introspection.py
  L62 DatabaseIntrospection.get_table_description(self, cursor, table_name)
django/utils/http.py
  L206 base36_to_int(s)
  L413 limited_parse_qsl(qs, keep_blank_values=False, encoding='utf-8', errors='replace', fields_limit=None)
django/apps/config.py
  L82 AppConfig.create(cls, entry)
django/contrib/admin/options.py
  L368 BaseModelAdmin.lookup_allowed(self, lookup, value)
django/contrib/admin/checks.py
  L1058 InlineModelAdminChecks._check_max_num(self, obj)
  L859 ModelAdminChecks._check_list_max_show_all(self, obj)
  L424 BaseModelAdminChecks._check_radio_fields_key(self, obj, field_name, label)
django/db/models/fields/related_descriptors.py
  L779 ManyToManyDescriptor.through(self)
django/db/migrations/executor.py
  L82 MigrationExecutor.migrate(self, targets, plan=None, state=None, fake=False, fake_initial=False)
  L281 MigrationExecutor.check_replacements(self)
django/contrib/postgres/fields/array.py
  L188 ArrayField.formfield(self, **kwargs)
django/db/models/sql/subqueries.py
  L131 UpdateQuery.add_update_fields(self, values_seq)
django/db/models/sql/compiler.py
  L1164 SQLInsertCompiler.field_as_sql(self, field, val)
  L1196 SQLInsertCompiler.prepare_value(self, field, value)
django/contrib/postgres/indexes.py
  L14 PostgresIndex.max_name_length(self)
django/db/migrations/questioner.py
  L143 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
  L162 InteractiveMigrationQuestioner.ask_not_null_alteration(self, field_name, model_name)
django/utils/functional.py
  L347 SimpleLazyObject.__init__(self, func)
django/middleware/csrf.py
  L57 _unsalt_cipher_token(token)
django/core/management/commands/makemigrations.py
  L26 Command.add_arguments(self, parser)
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
