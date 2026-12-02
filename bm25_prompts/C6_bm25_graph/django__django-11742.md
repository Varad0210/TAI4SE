# django__django-11742 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `django/db/models/fields/__init__.py` |
| Gold in BM25 view | ✅ #1 of 54 files |
| View tokens | 3048 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `django/db/models/fields/__init__.py` |
| SWE-agent `none` | ✅ | submitted | 9 | `django/db/models/fields/__init__.py` |
| SWE-agent `mask` | ✅ | submitted | 13 | `django/db/models/fields/__init__.py` |
| SWE-agent `custom` | ✅ | submitted | 11 | `django/db/models/fields/__init__.py` |

## Issue

```text
Add check to ensure max_length fits longest choice.
Description
	
There is currently no check to ensure that Field.max_length is large enough to fit the longest value in Field.choices.
This would be very helpful as often this mistake is not noticed until an attempt is made to save a record with those values that are too long.

```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/db/models/fields/__init__.py  ◀ GOLD
  L2013 TextField.formfield(self, **kwargs)  ◀ GOLD
    overrides: Field.formfield  ◀ GOLD
  L998 CharField.formfield(self, **kwargs)  ◀ GOLD
    calls: BaseStorage.update, SessionBase.update  ◀ GOLD
    overrides: Field.formfield  ◀ GOLD
  L1693 IntegerField._check_max_length_warning(self)  ◀ GOLD
    called by: IntegerField.check  ◀ GOLD
  L960 CharField._check_max_length_attribute(self, **kwargs)  ◀ GOLD
    called by: CharField.check  ◀ GOLD
  L1556 EmailField.__init__(self, *args, **kwargs)  ◀ GOLD
  L2183 BinaryField.__init__(self, *args, **kwargs)  ◀ GOLD
    calls: ListMixin.append, Element.append  ◀ GOLD
  L1962 SlugField.__init__(self, *args, max_length=50, db_index=True, allow_unicode=False, **kwargs)  ◀ GOLD
  L2164 URLField.deconstruct(self)  ◀ GOLD
  L1968 SlugField.deconstruct(self)  ◀ GOLD
  L981 CharField.cast_db_type(self, connection)  ◀ GOLD
  L1846 GenericIPAddressField.deconstruct(self)  ◀ GOLD
    overrides: Field.deconstruct  ◀ GOLD
  L1561 EmailField.deconstruct(self)  ◀ GOLD
  L400 Field.deconstruct(self)  ◀ GOLD
  L1603 FilePathField.deconstruct(self)  ◀ GOLD
    overrides: Field.deconstruct  ◀ GOLD
  L950 CharField.__init__(self, *args, **kwargs)  ◀ GOLD
    calls: ListMixin.append, Element.append  ◀ GOLD
  L135 Field.__init__(self, verbose_name=None, name=None, primary_key=False, max_length=None, unique=False, blank=False, null=False, db_index=False, rel=None, default=NOT_PROVIDED, editable=True, serialize=True, unique_for_date=None, unique_for_month=None, unique_for_year=None, choices=None, help_text='', db_column=None, db_tablespace=None, auto_created=False, validators=(), error_messages=None)  ◀ GOLD
    calls: BaseStorage.update, SessionBase.update, _MappingCache.update  ◀ GOLD
  L858 Field.formfield(self, form_class=None, choices_form_class=None, **kwargs)  ◀ GOLD
    calls: Field.get_choices, BaseStorage.update, SessionBase.update  ◀ GOLD
  L2254 UUIDField.deconstruct(self)  ◀ GOLD
    overrides: Field.deconstruct  ◀ GOLD
  L1794 IPAddressField.__init__(self, *args, **kwargs)  ◀ GOLD
  L1798 IPAddressField.deconstruct(self)  ◀ GOLD
    overrides: Field.deconstruct  ◀ GOLD
  L728 Field.contribute_to_class(self, cls, name, private_only=False)  ◀ GOLD
  L809 Field.get_choices(self, include_blank=True, blank_choice=BLANK_CHOICE_DASH, limit_choices_to=None, ordering=())  ◀ GOLD
    called by: Field.formfield  ◀ GOLD
  L2250 UUIDField.__init__(self, verbose_name=None, **kwargs)  ◀ GOLD
  L1687 IntegerField.check(self, **kwargs)  ◀ GOLD
    calls: IntegerField._check_max_length_warning  ◀ GOLD
  L954 CharField.check(self, **kwargs)  ◀ GOLD
    calls: CharField._check_max_length_attribute  ◀ GOLD
  L2160 URLField.__init__(self, verbose_name=None, name=None, **kwargs)  ◀ GOLD
[#2] django/core/files/storage.py
  L71 Storage.get_available_name(self, name, max_length=None)
    calls: Query.join, join
    called by: Storage.save
  L38 Storage.save(self, name, content, max_length=None)
    calls: Storage.get_available_name
[#3] django/contrib/postgres/forms/array.py
  L19 SimpleArrayField.__init__(self, base_field, *, delimiter=',', max_length=None, min_length=None, **kwargs)
    calls: ListMixin.append, Element.append
[#4] django/forms/fields.py
  L209 CharField.__init__(self, *, max_length=None, min_length=None, strip=True, empty_value='', **kwargs)
    calls: ListMixin.append, Element.append
  L547 FileField.to_python(self, data)
  L231 CharField.widget_attrs(self, widget)
  L542 FileField.__init__(self, *, max_length=None, allow_empty_file=False, **kwargs)
  L333 DecimalField.to_python(self, value)
  L806 ChoiceField.valid_value(self, value)
  L896 TypedMultipleChoiceField._coerce(self, value)
    calls: ListMixin.append, Element.append
[#5] django/db/backends/base/schema.py
  L902 BaseDatabaseSchemaEditor._create_index_name(self, table_name, column_names, suffix='')
    calls: DatabaseOperations.max_name_length, BaseDatabaseOperations.max_name_length, PostgresIndex.max_name_length
[#6] django/db/backends/mysql/validation.py
  L29 DatabaseValidation.check_field_type(self, field, field_type)
    calls: ListMixin.append, Element.append
[#7] django/db/models/base.py
  L1746 Model._check_long_column_names(cls)
    calls: DatabaseOperations.max_name_length, BaseDatabaseOperations.max_name_length, PostgresIndex.max_name_length
  L659 Model.save(self, force_insert=False, force_update=False, using=None, update_fields=None)
    calls: Query.join, join
  L1058 Model._perform_unique_checks(self, unique_checks)
    calls: ListMixin.append, Element.append, Options.get_field
  L1573 Model._check_indexes(cls)
    calls: ListMixin.append, Element.append
[#8] django/db/models/fields/files.py
  L85 FieldFile.save(self, name, content, save=True)
  L265 FileField.deconstruct(self)
    overrides: Field.deconstruct
  L319 FileField.formfield(self, **kwargs)
    overrides: Field.formfield
  L309 FileField.save_form_data(self, instance, data)
  L150 FileDescriptor.__get__(self, instance, cls=None)
  L223 FileField.__init__(self, verbose_name=None, name=None, upload_to='', storage=None, **kwargs)
[#9] django/core/files/uploadhandler.py
  L156 MemoryFileUploadHandler.handle_raw_input(self, input_data, META, content_length, boundary, encoding=None)
    called by: MultiPartParser.parse
[#10] django/contrib/gis/utils/layermapping.py
  L343 LayerMapping.verify_ogr_field(self, ogr_field, model_field)
[#11] django/core/management/commands/inspectdb.py
  L232 Command.get_field_type(self, connection, table_name, row)
    calls: ListMixin.append, Element.append
[#12] django/test/testcases.py
  L716 SimpleTestCase.assertFieldOutput(self, fieldclass, valid, invalid, field_args=None, field_kwargs=None, empty_value='')
    calls: BaseStorage.update, SessionBase.update, _MappingCache.update
[#13] django/contrib/auth/checks.py
  L97 check_models_permissions(app_configs=None, **kwargs)
    calls: ListMixin.append, Element.append, Options.get_field
  L11 check_user_model(app_configs=None, **kwargs)
    calls: ListMixin.append, Element.append, Options.get_field
[#14] django/db/models/indexes.py
  L82 Index.set_name_with_model(self, model)
    calls: Options.get_field
[#15] django/contrib/auth/forms.py
  L183 AuthenticationForm.__init__(self, request=None, *args, **kwargs)
    calls: Options.get_field
[#16] django/forms/models.py
  L1221 ModelChoiceField._get_choices(self)
  L1109 InlineForeignKeyField.clean(self, value)
[#17] django/db/models/sql/query.py
  L640 Query.deferred_to_data(self, target, callback)
    calls: Options.get_field, BaseStorage.update
    called by: Query.get_loaded_field_names
  L2223 Query.is_nullable(self, field)
    called by: Query.split_exclude
  L2034 Query.get_loaded_field_names(self)
    calls: Query.deferred_to_data
  L1685 Query.split_exclude(self, filter_expr, can_reuse, names_with_path)
    calls: Query.is_nullable
  L1103 Query.check_related_objects(self, field, value, opts)
    calls: check_rel_lookup_compatibility
  [bridge] L926 Query.join(self, join, reuse=None, reuse_with_filtered_relation=False)
    called by: Storage.get_available_name, BaseDatabaseSchemaEditor._create_index_name, Model.save
[#18] django/db/backends/postgresql/operations.py
  L212 DatabaseOperations.max_name_length(self)
    called by: BaseDatabaseSchemaEditor._create_index_name, Model._check_long_column_names
    overrides: BaseDatabaseOperations.max_name_length
[#19] django/db/migrations/recorder.py
  L25 MigrationRecorder.Migration(cls)
[#20] django/db/models/query_utils.py
  L270 check_rel_lookup_compatibility(model, target_opts, field)
    called by: Query.check_related_objects
[#21] django/urls/resolvers.py
  L122 CheckURLMixin._check_pattern_startswith_slash(self)
[#22] django/contrib/messages/storage/cookie.py
  L94 CookieStorage._store(self, messages, response, remove_oldest=True, *args, **kwargs)
    calls: ListMixin.append, Element.append
[#23] django/http/multipartparser.py
  L104 MultiPartParser.parse(self)
    calls: MemoryFileUploadHandler.handle_raw_input, Query.join, join
[#24] django/core/cache/backends/base.py
  L238 BaseCache.validate_key(self, key)
[#25] django/template/defaulttags.py
  L1405 widthratio(parser, token)
  L1154 regroup(parser, token)
[#26] django/db/backends/sqlite3/operations.py
  L191 DatabaseOperations._references_graph(self)
[#27] django/db/backends/base/operations.py
  L275 BaseDatabaseOperations.max_name_length(self)
    called by: BaseDatabaseSchemaEditor._create_index_name, Model._check_long_column_names
[#28] django/utils/text.py
  L80 Truncator.chars(self, num, truncate=None, html=False)
[#29] django/db/backends/oracle/operations.py
  L381 DatabaseOperations._foreign_key_constraints(self)
[#30] django/db/models/fields/related.py
  L401 RelatedField.formfield(self, **kwargs)
    calls: BaseStorage.update, SessionBase.update
    overrides: Field.formfield
  L738 ForeignObject.contribute_to_related_class(self, cls, related)
    calls: ListMixin.append, Element.append
[#31] django/db/models/query.py
  L1127 QuerySet.only(self, *fields)
  [bridge] L729 QuerySet.update(self, **kwargs)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
[#32] django/db/backends/mysql/introspection.py
  L62 DatabaseIntrospection.get_table_description(self, cursor, table_name)
    calls: ListMixin.append, Element.append
[#33] django/utils/http.py
  L206 base36_to_int(s)
  L413 limited_parse_qsl(qs, keep_blank_values=False, encoding='utf-8', errors='replace', fields_limit=None)
    calls: ListMixin.append, Element.append
[#34] django/apps/config.py
  L82 AppConfig.create(cls, entry)
    calls: Query.join, join
[#35] django/contrib/admin/options.py
  L368 BaseModelAdmin.lookup_allowed(self, lookup, value)
    calls: ListMixin.append, Element.append, Options.get_field
[#36] django/contrib/admin/checks.py
  L1058 InlineModelAdminChecks._check_max_num(self, obj)
  L859 ModelAdminChecks._check_list_max_show_all(self, obj)
  L424 BaseModelAdminChecks._check_radio_fields_key(self, obj, field_name, label)
    calls: Options.get_field
[#37] django/db/models/fields/related_descriptors.py
  L779 ManyToManyDescriptor.through(self)
[#38] django/db/migrations/executor.py
  L82 MigrationExecutor.migrate(self, targets, plan=None, state=None, fake=False, fake_initial=False)
    calls: MigrationExecutor.check_replacements
  L281 MigrationExecutor.check_replacements(self)
    called by: MigrationExecutor.migrate
[#39] django/contrib/postgres/fields/array.py
  L188 ArrayField.formfield(self, **kwargs)
    overrides: Field.formfield
[#40] django/db/models/sql/subqueries.py
  L131 UpdateQuery.add_update_fields(self, values_seq)
    calls: ListMixin.append, Element.append
[#41] django/db/models/sql/compiler.py
  L1164 SQLInsertCompiler.field_as_sql(self, field, val)
  L1196 SQLInsertCompiler.prepare_value(self, field, value)
[#42] django/contrib/postgres/indexes.py
  L14 PostgresIndex.max_name_length(self)
    called by: BaseDatabaseSchemaEditor._create_index_name, Model._check_long_column_names
[#43] django/db/migrations/questioner.py
  L143 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
  L162 InteractiveMigrationQuestioner.ask_not_null_alteration(self, field_name, model_name)
[#44] django/utils/functional.py
  L347 SimpleLazyObject.__init__(self, func)
[#45] django/middleware/csrf.py
  L57 _unsalt_cipher_token(token)
    calls: Query.join, join
[#46] django/core/management/commands/makemigrations.py
  L26 Command.add_arguments(self, parser)
[#47] django/contrib/gis/geos/mutable_list.py
  [bridge] L185 ListMixin.append(self, val)
    called by: SimpleArrayField.__init__, CharField.__init__ [django/forms/fields.py], DatabaseValidation.check_field_type
[#48] django/test/html.py
  [bridge] L22 Element.append(self, element)
    called by: SimpleArrayField.__init__, CharField.__init__ [django/forms/fields.py], DatabaseValidation.check_field_type
[#49] django/db/models/options.py
  [bridge] L560 Options.get_field(self, field_name)
    called by: check_models_permissions, Index.set_name_with_model, AuthenticationForm.__init__
[#50] django/template/defaultfilters.py
  [bridge] L525 join(value, arg, autoescape=True)
    called by: Storage.get_available_name, BaseDatabaseSchemaEditor._create_index_name, Model.save
[#51] django/contrib/messages/storage/base.py
  [bridge] L115 BaseStorage.update(self, response)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
[#52] django/contrib/sessions/backends/base.py
  [bridge] L127 SessionBase.update(self, dict_)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
[#53] django/contrib/staticfiles/storage.py
  [bridge] L452 _MappingCache.update(self, data)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
[#54] django/core/serializers/base.py
  [bridge] L49 ProgressBar.update(self, count)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
```

## Pure 10k model response

```text
REASONING: The issue involves checking if `Field.max_length` is sufficient to hold the longest value in `Field.choices`. This requires modifying the `formfield` method of `CharField` and `TextField` to include this check. The `formfield` method is where the `max_length` attribute is set, so we need to modify this method to ensure it checks the maximum length of the choices.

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
    overrides: Field.formfield
  L998 CharField.formfield(self, **kwargs)
    calls: BaseStorage.update, SessionBase.update
    overrides: Field.formfield
  L1693 IntegerField._check_max_length_warning(self)
    called by: IntegerField.check
  L960 CharField._check_max_length_attribute(self, **kwargs)
    called by: CharField.check
  L1556 EmailField.__init__(self, *args, **kwargs)
  L2183 BinaryField.__init__(self, *args, **kwargs)
    calls: ListMixin.append, Element.append
  L1962 SlugField.__init__(self, *args, max_length=50, db_index=True, allow_unicode=False, **kwargs)
  L2164 URLField.deconstruct(self)
  L1968 SlugField.deconstruct(self)
  L981 CharField.cast_db_type(self, connection)
  L1846 GenericIPAddressField.deconstruct(self)
    overrides: Field.deconstruct
  L1561 EmailField.deconstruct(self)
  L400 Field.deconstruct(self)
  L1603 FilePathField.deconstruct(self)
    overrides: Field.deconstruct
  L950 CharField.__init__(self, *args, **kwargs)
    calls: ListMixin.append, Element.append
  L135 Field.__init__(self, verbose_name=None, name=None, primary_key=False, max_length=None, unique=False, blank=False, null=False, db_index=False, rel=None, default=NOT_PROVIDED, editable=True, serialize=True, unique_for_date=None, unique_for_month=None, unique_for_year=None, choices=None, help_text='', db_column=None, db_tablespace=None, auto_created=False, validators=(), error_messages=None)
    calls: BaseStorage.update, SessionBase.update, _MappingCache.update
  L858 Field.formfield(self, form_class=None, choices_form_class=None, **kwargs)
    calls: Field.get_choices, BaseStorage.update, SessionBase.update
  L2254 UUIDField.deconstruct(self)
    overrides: Field.deconstruct
  L1794 IPAddressField.__init__(self, *args, **kwargs)
  L1798 IPAddressField.deconstruct(self)
    overrides: Field.deconstruct
  L728 Field.contribute_to_class(self, cls, name, private_only=False)
  L809 Field.get_choices(self, include_blank=True, blank_choice=BLANK_CHOICE_DASH, limit_choices_to=None, ordering=())
    called by: Field.formfield
  L2250 UUIDField.__init__(self, verbose_name=None, **kwargs)
  L1687 IntegerField.check(self, **kwargs)
    calls: IntegerField._check_max_length_warning
  L954 CharField.check(self, **kwargs)
    calls: CharField._check_max_length_attribute
  L2160 URLField.__init__(self, verbose_name=None, name=None, **kwargs)
django/core/files/storage.py
  L71 Storage.get_available_name(self, name, max_length=None)
    calls: Query.join, join
    called by: Storage.save
  L38 Storage.save(self, name, content, max_length=None)
    calls: Storage.get_available_name
django/contrib/postgres/forms/array.py
  L19 SimpleArrayField.__init__(self, base_field, *, delimiter=',', max_length=None, min_length=None, **kwargs)
    calls: ListMixin.append, Element.append
django/forms/fields.py
  L209 CharField.__init__(self, *, max_length=None, min_length=None, strip=True, empty_value='', **kwargs)
    calls: ListMixin.append, Element.append
  L547 FileField.to_python(self, data)
  L231 CharField.widget_attrs(self, widget)
  L542 FileField.__init__(self, *, max_length=None, allow_empty_file=False, **kwargs)
  L333 DecimalField.to_python(self, value)
  L806 ChoiceField.valid_value(self, value)
  L896 TypedMultipleChoiceField._coerce(self, value)
    calls: ListMixin.append, Element.append
django/db/backends/base/schema.py
  L902 BaseDatabaseSchemaEditor._create_index_name(self, table_name, column_names, suffix='')
    calls: DatabaseOperations.max_name_length, BaseDatabaseOperations.max_name_length, PostgresIndex.max_name_length
django/db/backends/mysql/validation.py
  L29 DatabaseValidation.check_field_type(self, field, field_type)
    calls: ListMixin.append, Element.append
django/db/models/base.py
  L1746 Model._check_long_column_names(cls)
    calls: DatabaseOperations.max_name_length, BaseDatabaseOperations.max_name_length, PostgresIndex.max_name_length
  L659 Model.save(self, force_insert=False, force_update=False, using=None, update_fields=None)
    calls: Query.join, join
  L1058 Model._perform_unique_checks(self, unique_checks)
    calls: ListMixin.append, Element.append, Options.get_field
  L1573 Model._check_indexes(cls)
    calls: ListMixin.append, Element.append
django/db/models/fields/files.py
  L85 FieldFile.save(self, name, content, save=True)
  L265 FileField.deconstruct(self)
    overrides: Field.deconstruct
  L319 FileField.formfield(self, **kwargs)
    overrides: Field.formfield
  L309 FileField.save_form_data(self, instance, data)
  L150 FileDescriptor.__get__(self, instance, cls=None)
  L223 FileField.__init__(self, verbose_name=None, name=None, upload_to='', storage=None, **kwargs)
django/core/files/uploadhandler.py
  L156 MemoryFileUploadHandler.handle_raw_input(self, input_data, META, content_length, boundary, encoding=None)
    called by: MultiPartParser.parse
django/contrib/gis/utils/layermapping.py
  L343 LayerMapping.verify_ogr_field(self, ogr_field, model_field)
django/core/management/commands/inspectdb.py
  L232 Command.get_field_type(self, connection, table_name, row)
    calls: ListMixin.append, Element.append
django/test/testcases.py
  L716 SimpleTestCase.assertFieldOutput(self, fieldclass, valid, invalid, field_args=None, field_kwargs=None, empty_value='')
    calls: BaseStorage.update, SessionBase.update, _MappingCache.update
django/contrib/auth/checks.py
  L97 check_models_permissions(app_configs=None, **kwargs)
    calls: ListMixin.append, Element.append, Options.get_field
  L11 check_user_model(app_configs=None, **kwargs)
    calls: ListMixin.append, Element.append, Options.get_field
django/db/models/indexes.py
  L82 Index.set_name_with_model(self, model)
    calls: Options.get_field
django/contrib/auth/forms.py
  L183 AuthenticationForm.__init__(self, request=None, *args, **kwargs)
    calls: Options.get_field
django/forms/models.py
  L1221 ModelChoiceField._get_choices(self)
  L1109 InlineForeignKeyField.clean(self, value)
django/db/models/sql/query.py
  L640 Query.deferred_to_data(self, target, callback)
    calls: Options.get_field, BaseStorage.update
    called by: Query.get_loaded_field_names
  L2223 Query.is_nullable(self, field)
    called by: Query.split_exclude
  L2034 Query.get_loaded_field_names(self)
    calls: Query.deferred_to_data
  L1685 Query.split_exclude(self, filter_expr, can_reuse, names_with_path)
    calls: Query.is_nullable
  L1103 Query.check_related_objects(self, field, value, opts)
    calls: check_rel_lookup_compatibility
  [bridge] L926 Query.join(self, join, reuse=None, reuse_with_filtered_relation=False)
    called by: Storage.get_available_name, BaseDatabaseSchemaEditor._create_index_name, Model.save
django/db/backends/postgresql/operations.py
  L212 DatabaseOperations.max_name_length(self)
    called by: BaseDatabaseSchemaEditor._create_index_name, Model._check_long_column_names
    overrides: BaseDatabaseOperations.max_name_length
django/db/migrations/recorder.py
  L25 MigrationRecorder.Migration(cls)
django/db/models/query_utils.py
  L270 check_rel_lookup_compatibility(model, target_opts, field)
    called by: Query.check_related_objects
django/urls/resolvers.py
  L122 CheckURLMixin._check_pattern_startswith_slash(self)
django/contrib/messages/storage/cookie.py
  L94 CookieStorage._store(self, messages, response, remove_oldest=True, *args, **kwargs)
    calls: ListMixin.append, Element.append
django/http/multipartparser.py
  L104 MultiPartParser.parse(self)
    calls: MemoryFileUploadHandler.handle_raw_input, Query.join, join
django/core/cache/backends/base.py
  L238 BaseCache.validate_key(self, key)
django/template/defaulttags.py
  L1405 widthratio(parser, token)
  L1154 regroup(parser, token)
django/db/backends/sqlite3/operations.py
  L191 DatabaseOperations._references_graph(self)
django/db/backends/base/operations.py
  L275 BaseDatabaseOperations.max_name_length(self)
    called by: BaseDatabaseSchemaEditor._create_index_name, Model._check_long_column_names
django/utils/text.py
  L80 Truncator.chars(self, num, truncate=None, html=False)
django/db/backends/oracle/operations.py
  L381 DatabaseOperations._foreign_key_constraints(self)
django/db/models/fields/related.py
  L401 RelatedField.formfield(self, **kwargs)
    calls: BaseStorage.update, SessionBase.update
    overrides: Field.formfield
  L738 ForeignObject.contribute_to_related_class(self, cls, related)
    calls: ListMixin.append, Element.append
django/db/models/query.py
  L1127 QuerySet.only(self, *fields)
  [bridge] L729 QuerySet.update(self, **kwargs)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
django/db/backends/mysql/introspection.py
  L62 DatabaseIntrospection.get_table_description(self, cursor, table_name)
    calls: ListMixin.append, Element.append
django/utils/http.py
  L206 base36_to_int(s)
  L413 limited_parse_qsl(qs, keep_blank_values=False, encoding='utf-8', errors='replace', fields_limit=None)
    calls: ListMixin.append, Element.append
django/apps/config.py
  L82 AppConfig.create(cls, entry)
    calls: Query.join, join
django/contrib/admin/options.py
  L368 BaseModelAdmin.lookup_allowed(self, lookup, value)
    calls: ListMixin.append, Element.append, Options.get_field
django/contrib/admin/checks.py
  L1058 InlineModelAdminChecks._check_max_num(self, obj)
  L859 ModelAdminChecks._check_list_max_show_all(self, obj)
  L424 BaseModelAdminChecks._check_radio_fields_key(self, obj, field_name, label)
    calls: Options.get_field
django/db/models/fields/related_descriptors.py
  L779 ManyToManyDescriptor.through(self)
django/db/migrations/executor.py
  L82 MigrationExecutor.migrate(self, targets, plan=None, state=None, fake=False, fake_initial=False)
    calls: MigrationExecutor.check_replacements
  L281 MigrationExecutor.check_replacements(self)
    called by: MigrationExecutor.migrate
django/contrib/postgres/fields/array.py
  L188 ArrayField.formfield(self, **kwargs)
    overrides: Field.formfield
django/db/models/sql/subqueries.py
  L131 UpdateQuery.add_update_fields(self, values_seq)
    calls: ListMixin.append, Element.append
django/db/models/sql/compiler.py
  L1164 SQLInsertCompiler.field_as_sql(self, field, val)
  L1196 SQLInsertCompiler.prepare_value(self, field, value)
django/contrib/postgres/indexes.py
  L14 PostgresIndex.max_name_length(self)
    called by: BaseDatabaseSchemaEditor._create_index_name, Model._check_long_column_names
django/db/migrations/questioner.py
  L143 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
  L162 InteractiveMigrationQuestioner.ask_not_null_alteration(self, field_name, model_name)
django/utils/functional.py
  L347 SimpleLazyObject.__init__(self, func)
django/middleware/csrf.py
  L57 _unsalt_cipher_token(token)
    calls: Query.join, join
django/core/management/commands/makemigrations.py
  L26 Command.add_arguments(self, parser)
django/contrib/gis/geos/mutable_list.py
  [bridge] L185 ListMixin.append(self, val)
    called by: SimpleArrayField.__init__, CharField.__init__ [django/forms/fields.py], DatabaseValidation.check_field_type
django/test/html.py
  [bridge] L22 Element.append(self, element)
    called by: SimpleArrayField.__init__, CharField.__init__ [django/forms/fields.py], DatabaseValidation.check_field_type
django/db/models/options.py
  [bridge] L560 Options.get_field(self, field_name)
    called by: check_models_permissions, Index.set_name_with_model, AuthenticationForm.__init__
django/template/defaultfilters.py
  [bridge] L525 join(value, arg, autoescape=True)
    called by: Storage.get_available_name, BaseDatabaseSchemaEditor._create_index_name, Model.save
django/contrib/messages/storage/base.py
  [bridge] L115 BaseStorage.update(self, response)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
django/contrib/sessions/backends/base.py
  [bridge] L127 SessionBase.update(self, dict_)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
django/contrib/staticfiles/storage.py
  [bridge] L452 _MappingCache.update(self, data)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
django/core/serializers/base.py
  [bridge] L49 ProgressBar.update(self, count)
    called by: CharField.formfield, SimpleTestCase.assertFieldOutput, Query.deferred_to_data
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
