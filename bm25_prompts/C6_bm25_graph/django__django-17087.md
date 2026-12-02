# django__django-17087 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `django/db/migrations/serializer.py` |
| Gold in BM25 view | ❌ **not in view** |
| View tokens | 3737 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `django/db/migrations/operations/fields.py` |
| SWE-agent `none` | ❌ | context_overflow | 30 | — |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ❌ | step_limit | 30 | — |

## Issue

```text
Class methods from nested classes cannot be used as Field.default.
Description
	 
		(last modified by Mariusz Felisiak)
	 
Given the following model:
 
class Profile(models.Model):
	class Capability(models.TextChoices):
		BASIC = ("BASIC", "Basic")
		PROFESSIONAL = ("PROFESSIONAL", "Professional")
		
		@classmethod
		def default(cls) -> list[str]:
			return [cls.BASIC]
	capabilities = ArrayField(
		models.CharField(choices=Capability.choices, max_length=30, blank=True),
		null=True,
		default=Capability.default
	)
The resulting migration contained the following:
 # ...
	 migrations.AddField(
		 model_name='profile',
		 name='capabilities',
		 field=django.contrib.postgres.fields.ArrayField(base_field=models.CharField(blank=True, choices=[('BASIC', 'Basic'), ('PROFESSIONAL', 'Professional')], max_length=30), default=appname.models.Capability.default, null=True, size=None),
	 ),
 # ...
As you can see, migrations.AddField is passed as argument "default" a wrong value "appname.models.Capability.default", which leads to an error when trying to migrate. The right value should be "appname.models.Profile.Capability.default".

```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/db/migrations/recorder.py
  L25 MigrationRecorder.Migration(cls)
[#2] django/db/models/fields/__init__.py
  L1094 Field.formfield(self, form_class=None, choices_form_class=None, **kwargs)
    calls: Field.get_choices, Field.get_default, Field.has_default
  L180 Field.__init__(self, verbose_name=None, name=None, primary_key=False, max_length=None, unique=False, blank=False, null=False, db_index=False, rel=None, default=NOT_PROVIDED, editable=True, serialize=True, unique_for_date=None, unique_for_month=None, unique_for_year=None, choices=None, help_text='', db_column=None, db_tablespace=None, auto_created=False, validators=(), error_messages=None, db_comment=None, db_default=NOT_PROVIDED)
  L560 Field.deconstruct(self)
  L2482 TextField.formfield(self, **kwargs)
    overrides: Field.formfield
  L1036 Field.get_choices(self, include_blank=True, blank_choice=BLANK_CHOICE_DASH, limit_choices_to=None, ordering=())
    called by: Field.formfield, BooleanField.formfield, BaseModelAdmin.formfield_for_choice_field
  L1181 BooleanField.formfield(self, **kwargs)
    calls: ForeignObjectRel.get_choices, Field.get_choices
    overrides: Field.formfield
  L1290 CharField.formfield(self, **kwargs)
    overrides: Field.formfield
  L1202 CharField.description(self)
  L1909 EmailField.deconstruct(self)
  L319 Field._check_choices(self)
  L1216 CharField._check_max_length_attribute(self, **kwargs)
  L1268 CharField.cast_db_type(self, connection)
  L934 Field.contribute_to_class(self, cls, name, private_only=False)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], DatabaseSchemaEditor.add_field [django/db/backends/mysql/schema.py]
  L2057 IntegerField._check_max_length_warning(self)
  L2396 SlugField.__init__(self, *args, max_length=50, db_index=True, allow_unicode=False, **kwargs)
  L976 Field.pre_save(self, model_instance, add)
  L2657 BinaryField._check_str_default_value(self)
    calls: Field.has_default
  L711 Field.__reduce__(self)
  L1017 Field._get_default(self)
    calls: Field.has_default
    called by: Field.get_default
  L1195 CharField.__init__(self, *args, db_collation=None, **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
  L1012 Field.get_default(self)
    called by: Field.formfield, ForeignKey.get_default, BaseDatabaseSchemaEditor._effective_default
  [bridge] L1008 Field.has_default(self)
    called by: Field.formfield, MigrationAutodetector._generate_added_field, BooleanField.formfield
[#3] django/db/models/fields/reverse_related.py
  L173 ForeignObjectRel.get_choices(self, include_blank=True, blank_choice=BLANK_CHOICE_DASH, limit_choices_to=None, ordering=())
    called by: BooleanField.formfield, BaseModelAdmin.formfield_for_choice_field
[#4] django/db/migrations/autodetector.py
  L1023 MigrationAutodetector._generate_added_field(self, app_label, model_name, field_name)
    calls: InteractiveMigrationQuestioner.ask_auto_now_add_addition, InteractiveMigrationQuestioner.ask_not_null_addition, InteractiveMigrationQuestioner.ask_unique_callable_default_addition
  L1098 MigrationAutodetector.generate_altered_fields(self)
    calls: MigrationAutodetector._generate_added_field, NonInteractiveMigrationQuestioner.ask_not_null_alteration, InteractiveMigrationQuestioner.ask_not_null_alteration
[#5] django/db/migrations/operations/fields.py
  L82 AddField.deconstruct(self)
  L78 AddField.__init__(self, model_name, name, field, preserve_default=True)
  L208 AlterField.deconstruct(self)
  L101 AddField.database_forwards(self, app_label, schema_editor, from_state, to_state)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], DatabaseSchemaEditor.add_field [django/db/backends/mysql/schema.py]
  L204 AlterField.__init__(self, model_name, name, field, preserve_default=True)
  L92 AddField.state_forwards(self, app_label, state)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], DatabaseSchemaEditor.add_field [django/db/backends/mysql/schema.py]
  L227 AlterField.database_forwards(self, app_label, schema_editor, from_state, to_state)
    calls: ProjectState.alter_field, ModelState.get_field, Options.get_field
[#6] django/contrib/postgres/fields/array.py
  L26 ArrayField.__init__(self, base_field, size=None, **kwargs)
  L227 ArrayField.formfield(self, **kwargs)
    overrides: Field.formfield
  L56 ArrayField._choices_is_value(cls, value)
  L134 ArrayField.deconstruct(self)
    overrides: Field.deconstruct
  L195 ArrayField.validate(self, value, model_instance)
  L107 ArrayField.description(self)
[#7] django/contrib/gis/utils/ogrinspect.py
  L58 ogrinspect(*args, **kwargs)
    calls: _ogrinspect
  L129 _ogrinspect(data_source, model_name, geom_name='geom', layer_key=0, srid=None, multi_geom=False, name_field=None, imports=True, decimal=False, blank=False, null=False)
    calls: ListMixin.append, Element.append
    called by: ogrinspect
[#8] django/test/selenium.py
  L74 SeleniumTestCaseBase.get_capability(cls, browser)
[#9] django/contrib/gis/management/commands/ogrinspect.py
  L44 Command.add_arguments(self, parser)
[#10] django/contrib/admin/options.py
  L1050 ModelAdmin.get_action_choices(self, request, default_choices=models.BLANK_CHOICE_DASH)
    calls: ListMixin.append, Element.append, DummyList.append
  L228 BaseModelAdmin.formfield_for_choice_field(self, db_field, request, **kwargs)
    calls: ForeignObjectRel.get_choices, Field.get_choices
[#11] django/db/migrations/questioner.py
  L249 InteractiveMigrationQuestioner.ask_auto_now_add_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
  L166 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
  L325 NonInteractiveMigrationQuestioner.ask_not_null_alteration(self, field_name, model_name)
    called by: MigrationAutodetector.generate_altered_fields
  L189 InteractiveMigrationQuestioner.ask_not_null_alteration(self, field_name, model_name)
    called by: MigrationAutodetector.generate_altered_fields
  L269 InteractiveMigrationQuestioner.ask_unique_callable_default_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
    overrides: MigrationQuestioner.ask_unique_callable_default_addition
  L315 NonInteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
  L333 NonInteractiveMigrationQuestioner.ask_auto_now_add_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
  L84 MigrationQuestioner.ask_unique_callable_default_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
[#12] django/contrib/gis/gdal/layer.py
  L226 Layer.test_capability(self, capability)
[#13] django/db/backends/base/schema.py
  L289 BaseDatabaseSchemaEditor._iter_column_sql(self, column_db_type, params, model, field, field_db_params, include_default)
    calls: BaseDatabaseSchemaEditor.db_default_sql, BaseDatabaseSchemaEditor._column_default_sql, ListMixin.append
  L1275 BaseDatabaseSchemaEditor._alter_column_default_sql(self, model, old_field, new_field, drop=False)
    calls: BaseDatabaseSchemaEditor._column_default_sql, BaseDatabaseSchemaEditor.effective_default
    called by: BaseDatabaseSchemaEditor._alter_field
  L426 BaseDatabaseSchemaEditor._effective_default(field)
    calls: ForeignKey.get_default, Field.get_default, Field.has_default
  L874 BaseDatabaseSchemaEditor._alter_field(self, model, old_field, new_field, old_type, new_type, old_db_params, new_db_params, strict=False)
    calls: BaseDatabaseSchemaEditor._alter_column_default_sql, BaseDatabaseSchemaEditor.db_default_sql, ListMixin.append
  L409 BaseDatabaseSchemaEditor.db_default_sql(self, field)
    called by: BaseDatabaseSchemaEditor._iter_column_sql, BaseDatabaseSchemaEditor._alter_field
  L402 BaseDatabaseSchemaEditor._column_default_sql(self, field)
    called by: BaseDatabaseSchemaEditor._iter_column_sql, BaseDatabaseSchemaEditor._alter_column_default_sql
  [bridge] L449 BaseDatabaseSchemaEditor.effective_default(self, field)
    called by: BaseDatabaseSchemaEditor._iter_column_sql, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], BaseDatabaseSchemaEditor._alter_column_default_sql
[#14] django/contrib/admin/widgets.py
  L528 AutocompleteMixin.optgroups(self, name, value, attr=None)
    calls: ListMixin.append, Element.append, DummyList.append
[#15] django/db/models/base.py
  L1606 Model._check_default_pk(cls)
[#16] django/db/migrations/state.py
  L240 ProjectState.add_field(self, app_label, model_name, name, field, preserve_default)
    called by: AddField.database_forwards, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], Field.contribute_to_class
  L265 ProjectState.alter_field(self, app_label, model_name, name, field, preserve_default)
    called by: AlterField.database_forwards
  [bridge] L762 ModelState.get_field(self, field_name)
    called by: MigrationAutodetector._generate_added_field, AutocompleteMixin.optgroups, AddField.database_forwards
[#17] django/db/models/fields/related.py
  L1010 ForeignKey._check_on_delete(self)
    calls: Field.has_default
  L1132 ForeignKey.get_default(self)
    calls: Field.get_default
    called by: BaseDatabaseSchemaEditor._effective_default
  L1162 ForeignKey.formfield(self, *, using=None, **kwargs)
[#18] django/contrib/postgres/forms/array.py
  L20 SimpleArrayField.__init__(self, base_field, *, delimiter=',', max_length=None, min_length=None, **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
[#19] django/db/backends/sqlite3/schema.py
  L390 DatabaseSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field
    called by: AddField.database_forwards, Field.contribute_to_class
[#20] django/db/models/sql/query.py
  L2556 Query.is_nullable(self, field)
  L2575 get_order_dir(field, default='ASC')
[#21] django/core/management/commands/inspectdb.py
  L326 Command.get_field_type(self, connection, table_name, row)
    calls: ListMixin.append, Element.append, DummyList.append
[#22] django/forms/fields.py
  L265 CharField.__init__(self, *, max_length=None, min_length=None, strip=True, empty_value='', **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
  L618 EmailField.__init__(self, **kwargs)
  L98 Field.__init__(self, *, required=True, widget=None, label=None, initial=None, help_text='', error_messages=None, show_hidden_initial=False, validators=(), localize=False, disabled=False, label_suffix=None, template_name=None)
[#23] django/contrib/contenttypes/fields.py
  L312 GenericRelation.__init__(self, to, object_id_field='object_id', content_type_field='content_type', for_concrete_model=True, related_query_name=None, limit_choices_to=None, **kwargs)
[#24] django/contrib/gis/utils/layermapping.py
  L388 LayerMapping.verify_ogr_field(self, ogr_field, model_field)
[#25] django/contrib/auth/management/commands/createsuperuser.py
  L37 Command.add_arguments(self, parser)
    calls: ModelState.get_field, Options.get_field
  L266 Command._get_input_message(self, field, default=None)
[#26] django/contrib/postgres/fields/ranges.py
  L57 RangeField.__init__(self, *args, **kwargs)
[#27] django/db/backends/mysql/schema.py
  L104 DatabaseSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py]
    called by: AddField.database_forwards
[#28] django/db/models/fields/files.py
  L292 FileField.deconstruct(self)
    overrides: Field.deconstruct
  L349 FileField.formfield(self, **kwargs)
    overrides: Field.formfield
[#29] django/contrib/admin/decorators.py
  L80 register(*models, site=None)
[#30] django/forms/models.py
  L1142 BaseInlineFormSet.get_default_prefix(cls)
  L136 fields_for_model(model, fields=None, exclude=None, widgets=None, formfield_callback=None, localized_fields=None, labels=None, help_texts=None, error_messages=None, field_classes=None, *, apply_limit_choices_to=True, form_declared_fields=None)
    calls: ListMixin.append, Element.append, DummyList.append
  L957 BaseModelFormSet.add_fields(self, form, index)
  L1448 ModelChoiceField.__init__(self, queryset, *, empty_label='---------', required=True, widget=None, label=None, initial=None, help_text='', to_field_name=None, limit_choices_to=None, blank=False, **kwargs)
[#31] django/db/models/options.py
  L257 Options._get_default_pk_class(self)
  L103 Options.__init__(self, meta, app_label=None)
  [bridge] L659 Options.get_field(self, field_name)
    called by: MigrationAutodetector._generate_added_field, AutocompleteMixin.optgroups, AddField.database_forwards
[#32] django/contrib/gis/db/backends/spatialite/schema.py
  L39 SpatialiteSchemaEditor.column_sql(self, model, field, include_default=False)
    calls: ListMixin.append, Element.append, DummyList.append
  [bridge] L112 SpatialiteSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py]
    called by: AddField.database_forwards
[#33] django/db/models/fields/mixins.py
  L34 CheckFieldDefaultMixin._check_default(self)
    calls: Field.has_default
[#34] django/contrib/auth/management/__init__.py
  L129 get_default_username(check_db=True, database=DEFAULT_DB_ALIAS)
    calls: ModelState.get_field, Options.get_field
[#35] django/core/serializers/base.py
  L362 deserialize_fk_value(field, field_value, using, handle_forward_references)
    calls: ModelState.get_field, Options.get_field
[#36] django/contrib/contenttypes/forms.py
  L55 BaseGenericInlineFormSet.get_default_prefix(cls)
[#37] django/contrib/gis/sitemaps/views.py
  L61 kmz(request, label, model, field_name=None, using=DEFAULT_DB_ALIAS)
[#38] django/core/management/commands/dumpdata.py
  L36 Command.add_arguments(self, parser)
[#39] django/contrib/postgres/aggregates/general.py
  L61 JSONBAgg.__init__(self, *expressions, default=None, **extra)
[#40] django/db/models/sql/compiler.py
  L950 SQLCompiler.get_default_columns(self, select_mask, start_alias=None, opts=None, from_parent=None)
    calls: ListMixin.append, Element.append, DummyList.append
[#41] django/db/migrations/executor.py
  L307 MigrationExecutor.detect_soft_applied(self, project_state, migration)
    calls: ModelState.get_field, Options.get_field
[#42] django/db/models/query.py
  L1610 QuerySet._annotate(self, args, kwargs, select=True)
[#43] django/contrib/gis/geos/mutable_list.py
  [bridge] L187 ListMixin.append(self, val)
    called by: ModelAdmin.get_action_choices, _ogrinspect, BaseDatabaseSchemaEditor._iter_column_sql
[#44] django/test/html.py
  [bridge] L75 Element.append(self, element)
    called by: ModelAdmin.get_action_choices, _ogrinspect, BaseDatabaseSchemaEditor._iter_column_sql
[#45] django/test/runner.py
  [bridge] L137 DummyList.append(self, item)
    called by: ModelAdmin.get_action_choices, _ogrinspect, BaseDatabaseSchemaEditor._iter_column_sql
[#46] django/contrib/gis/db/backends/mysql/schema.py
  [bridge] L53 MySQLGISSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py]
    called by: AddField.database_forwards
[#47] django/contrib/gis/db/backends/oracle/schema.py
  [bridge] L87 OracleGISSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py]
    called by: AddField.database_forwards
```

## Pure 10k model response

```text
REASONING: The issue arises because the `default` parameter in the `AddField` operation is incorrectly set to `appname.models.Capability.default`, which refers to the class method `Capability.default` rather than the instance method `Profile.Capability.default`. This discrepancy causes the migration to fail when attempting to apply the default value.

FILES:
django/db/migrations/operations/fields.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Class methods from nested classes cannot be used as Field.default.
Description
	 
		(last modified by Mariusz Felisiak)
	 
Given the following model:
 
class Profile(models.Model):
	class Capability(models.TextChoices):
		BASIC = ("BASIC", "Basic")
		PROFESSIONAL = ("PROFESSIONAL", "Professional")
		
		@classmethod
		def default(cls) -> list[str]:
			return [cls.BASIC]
	capabilities = ArrayField(
		models.CharField(choices=Capability.choices, max_length=30, blank=True),
		null=True,
		default=Capability.default
	)
The resulting migration contained the following:
 # ...
	 migrations.AddField(
		 model_name='profile',
		 name='capabilities',
		 field=django.contrib.postgres.fields.ArrayField(base_field=models.CharField(blank=True, choices=[('BASIC', 'Basic'), ('PROFESSIONAL', 'Professional')], max_length=30), default=appname.models.Capability.default, null=True, size=None),
	 ),
 # ...
As you can see, migrations.AddField is passed as argument "default" a wrong value "appname.models.Capability.default", which leads to an error when trying to migrate. The right value should be "appname.models.Profile.Capability.default".

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
django/db/migrations/recorder.py
  L25 MigrationRecorder.Migration(cls)
django/db/models/fields/__init__.py
  L1094 Field.formfield(self, form_class=None, choices_form_class=None, **kwargs)
    calls: Field.get_choices, Field.get_default, Field.has_default
  L180 Field.__init__(self, verbose_name=None, name=None, primary_key=False, max_length=None, unique=False, blank=False, null=False, db_index=False, rel=None, default=NOT_PROVIDED, editable=True, serialize=True, unique_for_date=None, unique_for_month=None, unique_for_year=None, choices=None, help_text='', db_column=None, db_tablespace=None, auto_created=False, validators=(), error_messages=None, db_comment=None, db_default=NOT_PROVIDED)
  L560 Field.deconstruct(self)
  L2482 TextField.formfield(self, **kwargs)
    overrides: Field.formfield
  L1036 Field.get_choices(self, include_blank=True, blank_choice=BLANK_CHOICE_DASH, limit_choices_to=None, ordering=())
    called by: Field.formfield, BooleanField.formfield, BaseModelAdmin.formfield_for_choice_field
  L1181 BooleanField.formfield(self, **kwargs)
    calls: ForeignObjectRel.get_choices, Field.get_choices
    overrides: Field.formfield
  L1290 CharField.formfield(self, **kwargs)
    overrides: Field.formfield
  L1202 CharField.description(self)
  L1909 EmailField.deconstruct(self)
  L319 Field._check_choices(self)
  L1216 CharField._check_max_length_attribute(self, **kwargs)
  L1268 CharField.cast_db_type(self, connection)
  L934 Field.contribute_to_class(self, cls, name, private_only=False)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], DatabaseSchemaEditor.add_field [django/db/backends/mysql/schema.py]
  L2057 IntegerField._check_max_length_warning(self)
  L2396 SlugField.__init__(self, *args, max_length=50, db_index=True, allow_unicode=False, **kwargs)
  L976 Field.pre_save(self, model_instance, add)
  L2657 BinaryField._check_str_default_value(self)
    calls: Field.has_default
  L711 Field.__reduce__(self)
  L1017 Field._get_default(self)
    calls: Field.has_default
    called by: Field.get_default
  L1195 CharField.__init__(self, *args, db_collation=None, **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
  L1012 Field.get_default(self)
    called by: Field.formfield, ForeignKey.get_default, BaseDatabaseSchemaEditor._effective_default
  [bridge] L1008 Field.has_default(self)
    called by: Field.formfield, MigrationAutodetector._generate_added_field, BooleanField.formfield
django/db/models/fields/reverse_related.py
  L173 ForeignObjectRel.get_choices(self, include_blank=True, blank_choice=BLANK_CHOICE_DASH, limit_choices_to=None, ordering=())
    called by: BooleanField.formfield, BaseModelAdmin.formfield_for_choice_field
django/db/migrations/autodetector.py
  L1023 MigrationAutodetector._generate_added_field(self, app_label, model_name, field_name)
    calls: InteractiveMigrationQuestioner.ask_auto_now_add_addition, InteractiveMigrationQuestioner.ask_not_null_addition, InteractiveMigrationQuestioner.ask_unique_callable_default_addition
  L1098 MigrationAutodetector.generate_altered_fields(self)
    calls: MigrationAutodetector._generate_added_field, NonInteractiveMigrationQuestioner.ask_not_null_alteration, InteractiveMigrationQuestioner.ask_not_null_alteration
django/db/migrations/operations/fields.py
  L82 AddField.deconstruct(self)
  L78 AddField.__init__(self, model_name, name, field, preserve_default=True)
  L208 AlterField.deconstruct(self)
  L101 AddField.database_forwards(self, app_label, schema_editor, from_state, to_state)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], DatabaseSchemaEditor.add_field [django/db/backends/mysql/schema.py]
  L204 AlterField.__init__(self, model_name, name, field, preserve_default=True)
  L92 AddField.state_forwards(self, app_label, state)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], DatabaseSchemaEditor.add_field [django/db/backends/mysql/schema.py]
  L227 AlterField.database_forwards(self, app_label, schema_editor, from_state, to_state)
    calls: ProjectState.alter_field, ModelState.get_field, Options.get_field
django/contrib/postgres/fields/array.py
  L26 ArrayField.__init__(self, base_field, size=None, **kwargs)
  L227 ArrayField.formfield(self, **kwargs)
    overrides: Field.formfield
  L56 ArrayField._choices_is_value(cls, value)
  L134 ArrayField.deconstruct(self)
    overrides: Field.deconstruct
  L195 ArrayField.validate(self, value, model_instance)
  L107 ArrayField.description(self)
django/contrib/gis/utils/ogrinspect.py
  L58 ogrinspect(*args, **kwargs)
    calls: _ogrinspect
  L129 _ogrinspect(data_source, model_name, geom_name='geom', layer_key=0, srid=None, multi_geom=False, name_field=None, imports=True, decimal=False, blank=False, null=False)
    calls: ListMixin.append, Element.append
    called by: ogrinspect
django/test/selenium.py
  L74 SeleniumTestCaseBase.get_capability(cls, browser)
django/contrib/gis/management/commands/ogrinspect.py
  L44 Command.add_arguments(self, parser)
django/contrib/admin/options.py
  L1050 ModelAdmin.get_action_choices(self, request, default_choices=models.BLANK_CHOICE_DASH)
    calls: ListMixin.append, Element.append, DummyList.append
  L228 BaseModelAdmin.formfield_for_choice_field(self, db_field, request, **kwargs)
    calls: ForeignObjectRel.get_choices, Field.get_choices
django/db/migrations/questioner.py
  L249 InteractiveMigrationQuestioner.ask_auto_now_add_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
  L166 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
  L325 NonInteractiveMigrationQuestioner.ask_not_null_alteration(self, field_name, model_name)
    called by: MigrationAutodetector.generate_altered_fields
  L189 InteractiveMigrationQuestioner.ask_not_null_alteration(self, field_name, model_name)
    called by: MigrationAutodetector.generate_altered_fields
  L269 InteractiveMigrationQuestioner.ask_unique_callable_default_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
    overrides: MigrationQuestioner.ask_unique_callable_default_addition
  L315 NonInteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
  L333 NonInteractiveMigrationQuestioner.ask_auto_now_add_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
  L84 MigrationQuestioner.ask_unique_callable_default_addition(self, field_name, model_name)
    called by: MigrationAutodetector._generate_added_field
django/contrib/gis/gdal/layer.py
  L226 Layer.test_capability(self, capability)
django/db/backends/base/schema.py
  L289 BaseDatabaseSchemaEditor._iter_column_sql(self, column_db_type, params, model, field, field_db_params, include_default)
    calls: BaseDatabaseSchemaEditor.db_default_sql, BaseDatabaseSchemaEditor._column_default_sql, ListMixin.append
  L1275 BaseDatabaseSchemaEditor._alter_column_default_sql(self, model, old_field, new_field, drop=False)
    calls: BaseDatabaseSchemaEditor._column_default_sql, BaseDatabaseSchemaEditor.effective_default
    called by: BaseDatabaseSchemaEditor._alter_field
  L426 BaseDatabaseSchemaEditor._effective_default(field)
    calls: ForeignKey.get_default, Field.get_default, Field.has_default
  L874 BaseDatabaseSchemaEditor._alter_field(self, model, old_field, new_field, old_type, new_type, old_db_params, new_db_params, strict=False)
    calls: BaseDatabaseSchemaEditor._alter_column_default_sql, BaseDatabaseSchemaEditor.db_default_sql, ListMixin.append
  L409 BaseDatabaseSchemaEditor.db_default_sql(self, field)
    called by: BaseDatabaseSchemaEditor._iter_column_sql, BaseDatabaseSchemaEditor._alter_field
  L402 BaseDatabaseSchemaEditor._column_default_sql(self, field)
    called by: BaseDatabaseSchemaEditor._iter_column_sql, BaseDatabaseSchemaEditor._alter_column_default_sql
  [bridge] L449 BaseDatabaseSchemaEditor.effective_default(self, field)
    called by: BaseDatabaseSchemaEditor._iter_column_sql, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], BaseDatabaseSchemaEditor._alter_column_default_sql
django/contrib/admin/widgets.py
  L528 AutocompleteMixin.optgroups(self, name, value, attr=None)
    calls: ListMixin.append, Element.append, DummyList.append
django/db/models/base.py
  L1606 Model._check_default_pk(cls)
django/db/migrations/state.py
  L240 ProjectState.add_field(self, app_label, model_name, name, field, preserve_default)
    called by: AddField.database_forwards, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py], Field.contribute_to_class
  L265 ProjectState.alter_field(self, app_label, model_name, name, field, preserve_default)
    called by: AlterField.database_forwards
  [bridge] L762 ModelState.get_field(self, field_name)
    called by: MigrationAutodetector._generate_added_field, AutocompleteMixin.optgroups, AddField.database_forwards
django/db/models/fields/related.py
  L1010 ForeignKey._check_on_delete(self)
    calls: Field.has_default
  L1132 ForeignKey.get_default(self)
    calls: Field.get_default
    called by: BaseDatabaseSchemaEditor._effective_default
  L1162 ForeignKey.formfield(self, *, using=None, **kwargs)
django/contrib/postgres/forms/array.py
  L20 SimpleArrayField.__init__(self, base_field, *, delimiter=',', max_length=None, min_length=None, **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
django/db/backends/sqlite3/schema.py
  L390 DatabaseSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field
    called by: AddField.database_forwards, Field.contribute_to_class
django/db/models/sql/query.py
  L2556 Query.is_nullable(self, field)
  L2575 get_order_dir(field, default='ASC')
django/core/management/commands/inspectdb.py
  L326 Command.get_field_type(self, connection, table_name, row)
    calls: ListMixin.append, Element.append, DummyList.append
django/forms/fields.py
  L265 CharField.__init__(self, *, max_length=None, min_length=None, strip=True, empty_value='', **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
  L618 EmailField.__init__(self, **kwargs)
  L98 Field.__init__(self, *, required=True, widget=None, label=None, initial=None, help_text='', error_messages=None, show_hidden_initial=False, validators=(), localize=False, disabled=False, label_suffix=None, template_name=None)
django/contrib/contenttypes/fields.py
  L312 GenericRelation.__init__(self, to, object_id_field='object_id', content_type_field='content_type', for_concrete_model=True, related_query_name=None, limit_choices_to=None, **kwargs)
django/contrib/gis/utils/layermapping.py
  L388 LayerMapping.verify_ogr_field(self, ogr_field, model_field)
django/contrib/auth/management/commands/createsuperuser.py
  L37 Command.add_arguments(self, parser)
    calls: ModelState.get_field, Options.get_field
  L266 Command._get_input_message(self, field, default=None)
django/contrib/postgres/fields/ranges.py
  L57 RangeField.__init__(self, *args, **kwargs)
django/db/backends/mysql/schema.py
  L104 DatabaseSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py]
    called by: AddField.database_forwards
django/db/models/fields/files.py
  L292 FileField.deconstruct(self)
    overrides: Field.deconstruct
  L349 FileField.formfield(self, **kwargs)
    overrides: Field.formfield
django/contrib/admin/decorators.py
  L80 register(*models, site=None)
django/forms/models.py
  L1142 BaseInlineFormSet.get_default_prefix(cls)
  L136 fields_for_model(model, fields=None, exclude=None, widgets=None, formfield_callback=None, localized_fields=None, labels=None, help_texts=None, error_messages=None, field_classes=None, *, apply_limit_choices_to=True, form_declared_fields=None)
    calls: ListMixin.append, Element.append, DummyList.append
  L957 BaseModelFormSet.add_fields(self, form, index)
  L1448 ModelChoiceField.__init__(self, queryset, *, empty_label='---------', required=True, widget=None, label=None, initial=None, help_text='', to_field_name=None, limit_choices_to=None, blank=False, **kwargs)
django/db/models/options.py
  L257 Options._get_default_pk_class(self)
  L103 Options.__init__(self, meta, app_label=None)
  [bridge] L659 Options.get_field(self, field_name)
    called by: MigrationAutodetector._generate_added_field, AutocompleteMixin.optgroups, AddField.database_forwards
django/contrib/gis/db/backends/spatialite/schema.py
  L39 SpatialiteSchemaEditor.column_sql(self, model, field, include_default=False)
    calls: ListMixin.append, Element.append, DummyList.append
  [bridge] L112 SpatialiteSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py]
    called by: AddField.database_forwards
django/db/models/fields/mixins.py
  L34 CheckFieldDefaultMixin._check_default(self)
    calls: Field.has_default
django/contrib/auth/management/__init__.py
  L129 get_default_username(check_db=True, database=DEFAULT_DB_ALIAS)
    calls: ModelState.get_field, Options.get_field
django/core/serializers/base.py
  L362 deserialize_fk_value(field, field_value, using, handle_forward_references)
    calls: ModelState.get_field, Options.get_field
django/contrib/contenttypes/forms.py
  L55 BaseGenericInlineFormSet.get_default_prefix(cls)
django/contrib/gis/sitemaps/views.py
  L61 kmz(request, label, model, field_name=None, using=DEFAULT_DB_ALIAS)
django/core/management/commands/dumpdata.py
  L36 Command.add_arguments(self, parser)
django/contrib/postgres/aggregates/general.py
  L61 JSONBAgg.__init__(self, *expressions, default=None, **extra)
django/db/models/sql/compiler.py
  L950 SQLCompiler.get_default_columns(self, select_mask, start_alias=None, opts=None, from_parent=None)
    calls: ListMixin.append, Element.append, DummyList.append
django/db/migrations/executor.py
  L307 MigrationExecutor.detect_soft_applied(self, project_state, migration)
    calls: ModelState.get_field, Options.get_field
django/db/models/query.py
  L1610 QuerySet._annotate(self, args, kwargs, select=True)
django/contrib/gis/geos/mutable_list.py
  [bridge] L187 ListMixin.append(self, val)
    called by: ModelAdmin.get_action_choices, _ogrinspect, BaseDatabaseSchemaEditor._iter_column_sql
django/test/html.py
  [bridge] L75 Element.append(self, element)
    called by: ModelAdmin.get_action_choices, _ogrinspect, BaseDatabaseSchemaEditor._iter_column_sql
django/test/runner.py
  [bridge] L137 DummyList.append(self, item)
    called by: ModelAdmin.get_action_choices, _ogrinspect, BaseDatabaseSchemaEditor._iter_column_sql
django/contrib/gis/db/backends/mysql/schema.py
  [bridge] L53 MySQLGISSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py]
    called by: AddField.database_forwards
django/contrib/gis/db/backends/oracle/schema.py
  [bridge] L87 OracleGISSchemaEditor.add_field(self, model, field)
    calls: ProjectState.add_field, DatabaseSchemaEditor.add_field [django/db/backends/sqlite3/schema.py]
    called by: AddField.database_forwards
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
