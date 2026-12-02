# django__django-13964 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `django/db/models/base.py` |
| Gold in BM25 view | ✅ #3 of 37 files |
| View tokens | 2113 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `django/db/models/base.py`, `django/db/models/fields/related_descriptors.py`, `django/db/models/fields/related.py` (+7) |
| SWE-agent `none` | ❌ | step_limit | 30 | — |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ❌ | submitted | 7 | `django/db/models/fields/related_descriptors.py` |

## Issue

```text
Saving parent object after setting on child leads to data loss for parents with non-numeric primary key.
Description
	 
		(last modified by Charlie DeTar)
	 
Given a model with a foreign key relation to another model that has a non-auto CharField as its primary key:
class Product(models.Model):
	sku = models.CharField(primary_key=True, max_length=50)
class Order(models.Model):
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
If the relation is initialized on the parent with an empty instance that does not yet specify its primary key, and the primary key is subsequently defined, the parent does not "see" the primary key's change:
with transaction.atomic():
	order = Order()
	order.product = Product()
	order.product.sku = "foo"
	order.product.save()
	order.save()
	assert Order.objects.filter(product_id="").exists() # Succeeds, but shouldn't
	assert Order.objects.filter(product=order.product).exists() # Fails
Instead of product_id being populated with product.sku, it is set to emptystring. The foreign key constraint which would enforce the existence of a product with sku="" is deferred until the transaction commits. The transaction does correctly fail on commit with a ForeignKeyViolation due to the non-existence of a product with emptystring as its primary key.
On the other hand, if the related unsaved instance is initialized with its primary key before assignment to the parent, it is persisted correctly:
with transaction.atomic():
	order = Order()
	order.product = Product(sku="foo")
	order.product.save()
	order.save()
	assert Order.objects.filter(product=order.product).exists() # succeeds
Committing the transaction also succeeds.
This may have something to do with how the Order.product_id field is handled at assignment, together with something about handling fetching of auto vs non-auto primary keys from the related instance.

```

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/db/models/options.py
  L252 Options._prepare(self, model)
  L780 Options._get_fields(self, forward=True, reverse=True, include_parents=True, include_hidden=False, seen_models=None)
  L587 Options.get_field(self, field_name)
  L467 Options.fields(self)
  L74 Options.__init__(self, meta, app_label=None)
[#2] django/contrib/contenttypes/fields.py
  L432 GenericRelation.contribute_to_class(self, cls, name, **kwargs)
  L335 GenericRelation._check_generic_foreign_key_existence(self)
  L358 GenericRelation._get_path_info_with_parent(self, filtered_relation)
  L290 GenericRelation.__init__(self, to, object_id_field='object_id', content_type_field='content_type', for_concrete_model=True, related_query_name=None, limit_choices_to=None, **kwargs)
[#3] django/db/models/base.py  ◀ GOLD
  L330 ModelBase._prepare(cls)  ◀ GOLD
  L809 Model._save_table(self, raw=False, cls=None, force_insert=False, force_update=False, using=None, update_fields=None)  ◀ GOLD
  L2100 method_set_order(self, ordered_obj, id_list, using=None)  ◀ GOLD
  L980 Model._get_next_or_previous_in_order(self, is_next)  ◀ GOLD
  L1561 Model._check_single_primary_key(cls)  ◀ GOLD
  L911 Model._prepare_related_fields_for_save(self, operation_name)  ◀ GOLD
  L1418 Model._check_id_field(cls)  ◀ GOLD
  L2110 method_get_order(self, ordered_obj)  ◀ GOLD
  L1083 Model._perform_unique_checks(self, unique_checks)  ◀ GOLD
  L730 Model.save_base(self, raw=False, force_insert=False, force_update=False, using=None, update_fields=None)  ◀ GOLD
  L2117 make_foreign_order_accessors(model, related_model)  ◀ GOLD
  L964 Model._get_next_or_previous_by_FIELD(self, field, is_next, **kwargs)  ◀ GOLD
  L1768 Model._check_ordering(cls)  ◀ GOLD
  L1299 Model._check_default_pk(cls)  ◀ GOLD
  L672 Model.save(self, force_insert=False, force_update=False, using=None, update_fields=None)  ◀ GOLD
  L874 Model._do_update(self, base_qs, using, pk_val, values, update_fields, forced_update)  ◀ GOLD
[#4] django/forms/forms.py
  L109 BaseForm.order_fields(self, field_order)
  L64 BaseForm.__init__(self, data=None, files=None, auto_id='id_%s', prefix=None, initial=None, error_class=ErrorList, label_suffix=None, empty_permitted=False, field_order=None, use_required_attribute=None, renderer=None)
[#5] django/db/models/query_utils.py
  L256 check_rel_lookup_compatibility(model, target_opts, field)
  L126 DeferredAttribute._check_parent_chain(self, instance)
[#6] django/db/migrations/autodetector.py
  L509 MigrationAutodetector.generate_created_models(self)
  L1191 MigrationAutodetector.generate_altered_order_with_respect_to(self)
  L897 MigrationAutodetector._generate_removed_field(self, app_label, model_name, field_name)
[#7] django/db/models/sql/compiler.py
  L149 SQLCompiler.collapse_group_by(self, expressions, having)
  L271 SQLCompiler.get_order_by(self)
  L724 SQLCompiler.find_ordering_name(self, name, opts, alias=None, default_order='ASC', already_seen=None)
  L497 SQLCompiler.as_sql(self, with_limits=True, with_col_aliases=False)
[#8] django/db/models/sql/query.py
  L887 Query.bump_prefix(self, outer_query)
  L2353 get_order_dir(field, default='ASC')
  L1957 Query.add_ordering(self, *ordering)
  L566 Query.combine(self, rhs, connector)
  L1474 Query.names_to_path(self, names, opts, allow_many=True, fail_on_missing=False)
[#9] django/db/backends/base/schema.py
  L16 _is_relevant_relation(relation, altered_field)
  L1290 BaseDatabaseSchemaEditor._constraint_names(self, model, column_names=None, unique=None, primary_key=None, index=None, foreign_key=None, check=None, type_=None, exclude=None)
  L596 BaseDatabaseSchemaEditor._alter_field(self, model, old_field, new_field, old_type, new_type, old_db_params, new_db_params, strict=False)
[#10] django/db/models/fields/related_descriptors.py
  L309 ForwardOneToOneDescriptor.__set__(self, instance, value)
  L383 ReverseOneToOneDescriptor.__get__(self, instance, cls=None)
  L156 ForwardManyToOneDescriptor.__get__(self, instance, cls=None)
[#11] django/contrib/admin/templatetags/admin_list.py
  L73 result_headers(cl)
[#12] django/db/backends/base/introspection.py
  L175 BaseDatabaseIntrospection.get_constraints(self, cursor, table_name)
[#13] django/db/models/indexes.py
  L142 Index.set_name_with_model(self, model)
[#14] django/db/models/fields/__init__.py
  L589 Field.get_pk_value_on_save(self, instance)
  L319 Field._check_null_allowed_for_primary_keys(self)
  L2463 AutoFieldMixin._check_primary_key(self)
  L2027 PositiveIntegerRelDbTypeMixin.rel_db_type(self, connection)
[#15] django/db/models/fields/related.py
  L653 ForeignObject.get_instance_value_for_fields(instance, fields)
[#16] django/db/models/query.py
  L463 QuerySet.bulk_create(self, objs, batch_size=None, ignore_conflicts=False)
  L682 QuerySet.in_bulk(self, id_list=None, *, field_name='pk')
  L641 QuerySet._earliest(self, *fields)
  L873 QuerySet.dates(self, field_name, kind, order='ASC')
  L1944 RelatedPopulator.__init__(self, klass_info, select, db)
  L1141 QuerySet.order_by(self, *field_names)
  L889 QuerySet.datetimes(self, field_name, kind, order='ASC', tzinfo=None, is_dst=None)
  L571 QuerySet.get_or_create(self, defaults=None, **kwargs)
  L1228 QuerySet.ordered(self)
[#17] django/db/migrations/operations/models.py
  L601 AlterOrderWithRespectTo.database_forwards(self, app_label, schema_editor, from_state, to_state)
  L631 AlterOrderWithRespectTo.describe(self)
  L581 AlterOrderWithRespectTo.__init__(self, name, order_with_respect_to)
  L622 AlterOrderWithRespectTo.references_field(self, model_name, name, app_label)
  L585 AlterOrderWithRespectTo.deconstruct(self)
  L124 CreateModel.reduce(self, operation, app_label)
  L596 AlterOrderWithRespectTo.state_forwards(self, app_label, state)
[#18] django/forms/formsets.py
  L246 BaseFormSet.ordered_forms(self)
[#19] django/db/backends/sqlite3/base.py
  L317 DatabaseWrapper.check_constraints(self, table_names=None)
[#20] django/contrib/admin/views/main.py
  L297 ChangeList.get_ordering(self, request, queryset)
  L402 ChangeList.get_ordering_field_columns(self)
  L273 ChangeList.get_ordering_field(self, field_name)
[#21] django/core/management/commands/inspectdb.py
  L38 Command.handle_inspection(self, options)
[#22] django/db/backends/postgresql/introspection.py
  L142 DatabaseIntrospection.get_constraints(self, cursor, table_name)
[#23] django/forms/models.py
  L961 BaseInlineFormSet.add_fields(self, form, index)
  L997 _get_foreign_key(parent_model, model, fk_name=None, can_fail=False)
  L822 BaseModelFormSet.add_fields(self, form, index)
  L1053 inlineformset_factory(parent_model, model, form=ModelForm, formset=BaseInlineFormSet, fk_name=None, fields=None, exclude=None, extra=3, can_order=False, can_delete=True, max_num=None, formfield_callback=None, widgets=None, validate_max=False, localized_fields=None, labels=None, help_texts=None, error_messages=None, min_num=None, validate_min=False, field_classes=None, absolute_max=None, can_delete_extra=True)
  L601 BaseModelFormSet._construct_form(self, i, **kwargs)
[#24] django/db/backends/mysql/base.py
  L289 DatabaseWrapper.check_constraints(self, table_names=None)
[#25] django/db/models/deletion.py
  L165 Collector.can_fast_delete(self, objs, from_field=None)
  L214 Collector.collect(self, objs, source=None, nullable=False, collect_related=True, source_attr=None, reverse_dependency=False, keep_parents=False, fail_on_restricted=True)
[#26] django/db/backends/oracle/introspection.py
  L235 DatabaseIntrospection.get_constraints(self, cursor, table_name)
[#27] django/contrib/admin/utils.py
  L288 _get_non_gfk_field(opts, name)
  L443 reverse_field_path(model, path)
[#28] django/db/models/fields/files.py
  L252 FileField._check_primary_key(self)
[#29] django/contrib/gis/utils/layermapping.py
  L402 LayerMapping.verify_fk(self, feat, rel_model, rel_mapping)
[#30] django/contrib/admin/checks.py
  L441 BaseModelAdminChecks._check_radio_fields_key(self, obj, field_name, label)
[#31] django/core/serializers/__init__.py
  L160 sort_dependencies(app_list, allow_cycles=False)
[#32] django/db/models/expressions.py
  L1277 Window.__init__(self, expression, partition_by=None, order_by=None, frame=None, output_field=None)
[#33] django/db/backends/oracle/schema.py
  L59 DatabaseSchemaEditor.alter_field(self, model, old_field, new_field, strict=False)
[#34] django/contrib/admin/options.py
  L431 BaseModelAdmin.to_field_allowed(self, request, to_field)
  L2166 InlineModelAdmin.has_add_permission(self, request, obj)
[#35] django/db/migrations/state.py
  L396 ModelState.from_model(cls, model, exclude_rels=False)
[#36] django/core/serializers/base.py
  L252 build_instance(Model, data, db)
[#37] django/db/backends/sqlite3/introspection.py
  L202 DatabaseIntrospection.get_primary_key_column(self, cursor, table_name)
```

## Pure 10k model response

```text
REASONING: The issue involves a problem with how Django handles foreign keys and primary keys, specifically when dealing with non-numeric primary keys. The problem arises because Django's ORM does not correctly handle the assignment of foreign keys when the related object is not yet saved. This can lead to data loss if the primary key is subsequently defined.

FILES:
django/db/models/base.py
django/db/models/fields/related_descriptors.py
django/db/models/fields/related.py
django/db/models/query.py
django/db/models/sql/compiler.py
django/db/models/sql/query.py
django/db/backends/base/schema.py
django/db/backends/base/introspection.py
django/db/models/indexes.py
django/db/models/fields/__init__.py
django/db/models/fields/related.py
django/db/models/query.py
django/db/migrations/operations/models.py
django/forms/formsets.py
django/db/backends/sqlite3/base.py
django/contrib/admin/views/main.py
django/core/management/commands/inspectdb.py
django/db/backends/postgresql/introspection.py
django/forms/models.py
django/db/backends/mysql/base.py
django/db/models/deletion.py
django/db/backends/oracle/introspection.py
django/contrib/admin/utils.py
django/db/models/fields/files.py
django/contrib/gis/utils/layermapping.py
django/contrib/admin/checks.py
django/core/serializers/__init__.py
django/db/models/expressions.py
django/db/backends/oracle/schema.py
django/contrib/admin/options.py
django/db/migrations/state.py
django/core/serializers/base.py
django/db/backends/sqlite3/introspection.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Saving parent object after setting on child leads to data loss for parents with non-numeric primary key.
Description
	 
		(last modified by Charlie DeTar)
	 
Given a model with a foreign key relation to another model that has a non-auto CharField as its primary key:
class Product(models.Model):
	sku = models.CharField(primary_key=True, max_length=50)
class Order(models.Model):
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
If the relation is initialized on the parent with an empty instance that does not yet specify its primary key, and the primary key is subsequently defined, the parent does not "see" the primary key's change:
with transaction.atomic():
	order = Order()
	order.product = Product()
	order.product.sku = "foo"
	order.product.save()
	order.save()
	assert Order.objects.filter(product_id="").exists() # Succeeds, but shouldn't
	assert Order.objects.filter(product=order.product).exists() # Fails
Instead of product_id being populated with product.sku, it is set to emptystring. The foreign key constraint which would enforce the existence of a product with sku="" is deferred until the transaction commits. The transaction does correctly fail on commit with a ForeignKeyViolation due to the non-existence of a product with emptystring as its primary key.
On the other hand, if the related unsaved instance is initialized with its primary key before assignment to the parent, it is persisted correctly:
with transaction.atomic():
	order = Order()
	order.product = Product(sku="foo")
	order.product.save()
	order.save()
	assert Order.objects.filter(product=order.product).exists() # succeeds
Committing the transaction also succeeds.
This may have something to do with how the Order.product_id field is handled at assignment, together with something about handling fetching of auto vs non-auto primary keys from the related instance.

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
django/db/models/options.py
  L252 Options._prepare(self, model)
  L780 Options._get_fields(self, forward=True, reverse=True, include_parents=True, include_hidden=False, seen_models=None)
  L587 Options.get_field(self, field_name)
  L467 Options.fields(self)
  L74 Options.__init__(self, meta, app_label=None)
django/contrib/contenttypes/fields.py
  L432 GenericRelation.contribute_to_class(self, cls, name, **kwargs)
  L335 GenericRelation._check_generic_foreign_key_existence(self)
  L358 GenericRelation._get_path_info_with_parent(self, filtered_relation)
  L290 GenericRelation.__init__(self, to, object_id_field='object_id', content_type_field='content_type', for_concrete_model=True, related_query_name=None, limit_choices_to=None, **kwargs)
django/db/models/base.py
  L330 ModelBase._prepare(cls)
  L809 Model._save_table(self, raw=False, cls=None, force_insert=False, force_update=False, using=None, update_fields=None)
  L2100 method_set_order(self, ordered_obj, id_list, using=None)
  L980 Model._get_next_or_previous_in_order(self, is_next)
  L1561 Model._check_single_primary_key(cls)
  L911 Model._prepare_related_fields_for_save(self, operation_name)
  L1418 Model._check_id_field(cls)
  L2110 method_get_order(self, ordered_obj)
  L1083 Model._perform_unique_checks(self, unique_checks)
  L730 Model.save_base(self, raw=False, force_insert=False, force_update=False, using=None, update_fields=None)
  L2117 make_foreign_order_accessors(model, related_model)
  L964 Model._get_next_or_previous_by_FIELD(self, field, is_next, **kwargs)
  L1768 Model._check_ordering(cls)
  L1299 Model._check_default_pk(cls)
  L672 Model.save(self, force_insert=False, force_update=False, using=None, update_fields=None)
  L874 Model._do_update(self, base_qs, using, pk_val, values, update_fields, forced_update)
django/forms/forms.py
  L109 BaseForm.order_fields(self, field_order)
  L64 BaseForm.__init__(self, data=None, files=None, auto_id='id_%s', prefix=None, initial=None, error_class=ErrorList, label_suffix=None, empty_permitted=False, field_order=None, use_required_attribute=None, renderer=None)
django/db/models/query_utils.py
  L256 check_rel_lookup_compatibility(model, target_opts, field)
  L126 DeferredAttribute._check_parent_chain(self, instance)
django/db/migrations/autodetector.py
  L509 MigrationAutodetector.generate_created_models(self)
  L1191 MigrationAutodetector.generate_altered_order_with_respect_to(self)
  L897 MigrationAutodetector._generate_removed_field(self, app_label, model_name, field_name)
django/db/models/sql/compiler.py
  L149 SQLCompiler.collapse_group_by(self, expressions, having)
  L271 SQLCompiler.get_order_by(self)
  L724 SQLCompiler.find_ordering_name(self, name, opts, alias=None, default_order='ASC', already_seen=None)
  L497 SQLCompiler.as_sql(self, with_limits=True, with_col_aliases=False)
django/db/models/sql/query.py
  L887 Query.bump_prefix(self, outer_query)
  L2353 get_order_dir(field, default='ASC')
  L1957 Query.add_ordering(self, *ordering)
  L566 Query.combine(self, rhs, connector)
  L1474 Query.names_to_path(self, names, opts, allow_many=True, fail_on_missing=False)
django/db/backends/base/schema.py
  L16 _is_relevant_relation(relation, altered_field)
  L1290 BaseDatabaseSchemaEditor._constraint_names(self, model, column_names=None, unique=None, primary_key=None, index=None, foreign_key=None, check=None, type_=None, exclude=None)
  L596 BaseDatabaseSchemaEditor._alter_field(self, model, old_field, new_field, old_type, new_type, old_db_params, new_db_params, strict=False)
django/db/models/fields/related_descriptors.py
  L309 ForwardOneToOneDescriptor.__set__(self, instance, value)
  L383 ReverseOneToOneDescriptor.__get__(self, instance, cls=None)
  L156 ForwardManyToOneDescriptor.__get__(self, instance, cls=None)
django/contrib/admin/templatetags/admin_list.py
  L73 result_headers(cl)
django/db/backends/base/introspection.py
  L175 BaseDatabaseIntrospection.get_constraints(self, cursor, table_name)
django/db/models/indexes.py
  L142 Index.set_name_with_model(self, model)
django/db/models/fields/__init__.py
  L589 Field.get_pk_value_on_save(self, instance)
  L319 Field._check_null_allowed_for_primary_keys(self)
  L2463 AutoFieldMixin._check_primary_key(self)
  L2027 PositiveIntegerRelDbTypeMixin.rel_db_type(self, connection)
django/db/models/fields/related.py
  L653 ForeignObject.get_instance_value_for_fields(instance, fields)
django/db/models/query.py
  L463 QuerySet.bulk_create(self, objs, batch_size=None, ignore_conflicts=False)
  L682 QuerySet.in_bulk(self, id_list=None, *, field_name='pk')
  L641 QuerySet._earliest(self, *fields)
  L873 QuerySet.dates(self, field_name, kind, order='ASC')
  L1944 RelatedPopulator.__init__(self, klass_info, select, db)
  L1141 QuerySet.order_by(self, *field_names)
  L889 QuerySet.datetimes(self, field_name, kind, order='ASC', tzinfo=None, is_dst=None)
  L571 QuerySet.get_or_create(self, defaults=None, **kwargs)
  L1228 QuerySet.ordered(self)
django/db/migrations/operations/models.py
  L601 AlterOrderWithRespectTo.database_forwards(self, app_label, schema_editor, from_state, to_state)
  L631 AlterOrderWithRespectTo.describe(self)
  L581 AlterOrderWithRespectTo.__init__(self, name, order_with_respect_to)
  L622 AlterOrderWithRespectTo.references_field(self, model_name, name, app_label)
  L585 AlterOrderWithRespectTo.deconstruct(self)
  L124 CreateModel.reduce(self, operation, app_label)
  L596 AlterOrderWithRespectTo.state_forwards(self, app_label, state)
django/forms/formsets.py
  L246 BaseFormSet.ordered_forms(self)
django/db/backends/sqlite3/base.py
  L317 DatabaseWrapper.check_constraints(self, table_names=None)
django/contrib/admin/views/main.py
  L297 ChangeList.get_ordering(self, request, queryset)
  L402 ChangeList.get_ordering_field_columns(self)
  L273 ChangeList.get_ordering_field(self, field_name)
django/core/management/commands/inspectdb.py
  L38 Command.handle_inspection(self, options)
django/db/backends/postgresql/introspection.py
  L142 DatabaseIntrospection.get_constraints(self, cursor, table_name)
django/forms/models.py
  L961 BaseInlineFormSet.add_fields(self, form, index)
  L997 _get_foreign_key(parent_model, model, fk_name=None, can_fail=False)
  L822 BaseModelFormSet.add_fields(self, form, index)
  L1053 inlineformset_factory(parent_model, model, form=ModelForm, formset=BaseInlineFormSet, fk_name=None, fields=None, exclude=None, extra=3, can_order=False, can_delete=True, max_num=None, formfield_callback=None, widgets=None, validate_max=False, localized_fields=None, labels=None, help_texts=None, error_messages=None, min_num=None, validate_min=False, field_classes=None, absolute_max=None, can_delete_extra=True)
  L601 BaseModelFormSet._construct_form(self, i, **kwargs)
django/db/backends/mysql/base.py
  L289 DatabaseWrapper.check_constraints(self, table_names=None)
django/db/models/deletion.py
  L165 Collector.can_fast_delete(self, objs, from_field=None)
  L214 Collector.collect(self, objs, source=None, nullable=False, collect_related=True, source_attr=None, reverse_dependency=False, keep_parents=False, fail_on_restricted=True)
django/db/backends/oracle/introspection.py
  L235 DatabaseIntrospection.get_constraints(self, cursor, table_name)
django/contrib/admin/utils.py
  L288 _get_non_gfk_field(opts, name)
  L443 reverse_field_path(model, path)
django/db/models/fields/files.py
  L252 FileField._check_primary_key(self)
django/contrib/gis/utils/layermapping.py
  L402 LayerMapping.verify_fk(self, feat, rel_model, rel_mapping)
django/contrib/admin/checks.py
  L441 BaseModelAdminChecks._check_radio_fields_key(self, obj, field_name, label)
django/core/serializers/__init__.py
  L160 sort_dependencies(app_list, allow_cycles=False)
django/db/models/expressions.py
  L1277 Window.__init__(self, expression, partition_by=None, order_by=None, frame=None, output_field=None)
django/db/backends/oracle/schema.py
  L59 DatabaseSchemaEditor.alter_field(self, model, old_field, new_field, strict=False)
django/contrib/admin/options.py
  L431 BaseModelAdmin.to_field_allowed(self, request, to_field)
  L2166 InlineModelAdmin.has_add_permission(self, request, obj)
django/db/migrations/state.py
  L396 ModelState.from_model(cls, model, exclude_rels=False)
django/core/serializers/base.py
  L252 build_instance(Model, data, db)
django/db/backends/sqlite3/introspection.py
  L202 DatabaseIntrospection.get_primary_key_column(self, cursor, table_name)
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
