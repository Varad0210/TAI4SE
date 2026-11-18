# django__django-16041 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `django/forms/formsets.py` |
| Gold in BM25 view | ✅ #1 of 32 files |
| View tokens | 4014 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `django/forms/formsets.py` |
| SWE-agent `none` | ✅ | submitted | 7 | `django/forms/formsets.py` |
| SWE-agent `mask` | ✅ | submitted | 7 | `django/forms/formsets.py` |
| SWE-agent `custom` | ✅ | submitted | 7 | `django/forms/formsets.py` |

## Issue

```text
Rendering empty_form crashes when empty_permitted is passed to form_kwargs
Description
	
Issue
When explicitly setting form_kwargs = {'empty_permitted':True} or form_kwargs = {'empty_permitted':False} , a KeyError occurs when rendering a template that uses a formset's empty_form.
Expected Behavior
empty_permitted is ignored for formset.empty_form since empty_permitted is irrelevant for empty_form, as empty_form is not meant to be used to pass data and therefore does not need to be validated.
Steps to Reproduce
# views.py
from django.shortcuts import render
from .models import MyModel
def test_view(request):
	context = {}
	ff = modelformset_factory(MyModel, fields = ['a_field'])
	context['formset'] = ff(
		queryset = MyModel.objects.none(),
		form_kwargs = {'empty_permitted':True} # or form_kwargs = {'empty_permitted':False}
	)
	return render(request, 'my_app/my_model_formset.html', context)
# urls.py
from django.urls import path, include
from .views import test_view
urlpatterns = [
	path('test', test_view)
]
# my_model_formset.html
{% extends "my_app/base.html" %}
{% block content %}
<form id="my-form" method="post">
 {% csrf_token %}
 {{ formset }}
 <input type="submit" value="Save">
</form>
{{ formset.empty_form }}
{% endblock %}

```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/forms/formsets.py  ◀ GOLD
  L259 BaseFormSet.empty_form(self)  ◀ GOLD
    calls: BaseFormSet.get_form_kwargs  ◀ GOLD
  L219 BaseFormSet._construct_form(self, i, **kwargs)  ◀ GOLD
    calls: BaseFormSet.initial_form_count  ◀ GOLD
    called by: BaseModelFormSet._construct_form, BaseInlineFormSet._construct_form  ◀ GOLD
  L210 BaseFormSet.get_form_kwargs(self, index)  ◀ GOLD
    called by: BaseFormSet.empty_form, LoginView.get_form_kwargs, PasswordChangeView.get_form_kwargs  ◀ GOLD
  L515 BaseFormSet.media(self)  ◀ GOLD
  L504 BaseFormSet.is_multipart(self)  ◀ GOLD
    called by: ModelAdmin.render_change_form  ◀ GOLD
  L351 BaseFormSet.non_form_errors(self)  ◀ GOLD
    called by: SimpleTestCase.assertFormsetError, AdminErrorList.__init__, BaseFormSet.is_valid  ◀ GOLD
  L83 BaseFormSet.__init__(self, data=None, files=None, auto_id='id_%s', prefix=None, initial=None, error_class=ErrorList, form_kwargs=None, error_messages=None)  ◀ GOLD
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update  ◀ GOLD
  L463 BaseFormSet.clean(self)  ◀ GOLD
    called by: BaseFormSet.full_clean  ◀ GOLD
  L531 formset_factory(form, formset=BaseFormSet, extra=1, can_order=False, can_delete=False, max_num=None, validate_max=False, min_num=None, validate_min=False, absolute_max=None, can_delete_extra=True, renderer=None)  ◀ GOLD
    called by: modelformset_factory  ◀ GOLD
  L378 BaseFormSet.is_valid(self)  ◀ GOLD
    calls: BaseFormSet.non_form_errors  ◀ GOLD
    called by: ModelAdmin.changelist_view, ModelAdmin._changeform_view  ◀ GOLD
  L395 BaseFormSet.full_clean(self)  ◀ GOLD
    calls: BaseFormSet.clean, BaseFormSet.is_valid  ◀ GOLD
    called by: BaseFormSet.non_form_errors  ◀ GOLD
  L527 BaseFormSet.get_context(self)  ◀ GOLD
  L147 BaseFormSet.management_form(self)  ◀ GOLD
    calls: BaseForm.full_clean, BaseFormSet.full_clean, BaseFormSet.initial_form_count  ◀ GOLD
  L368 BaseFormSet.total_error_count(self)  ◀ GOLD
    calls: BaseFormSet.non_form_errors  ◀ GOLD
  L192 BaseFormSet.initial_form_count(self)  ◀ GOLD
    called by: BaseFormSet._construct_form, BaseModelFormSet.initial_form_count, BaseFormSet.full_clean  ◀ GOLD
[#2] django/contrib/admin/helpers.py
  L382 InlineAdminFormSet.fields(self)
  L339 InlineAdminFormSet.__iter__(self)
  L468 InlineAdminForm.__init__(self, formset, form, fieldsets, prepopulated_fields, original, readonly_fields=None, model_admin=None, view_on_site_url=None)
  L199 AdminReadonlyField.__init__(self, form, field, is_first, model_admin=None)
  L547 AdminErrorList.__init__(self, form, inline_formsets)
    calls: BaseFormSet.non_form_errors, InlineAdminFormSet.non_form_errors
  L444 InlineAdminFormSet.non_form_errors(self)
    calls: BaseFormSet.non_form_errors
    called by: SimpleTestCase.assertFormsetError, AdminErrorList.__init__
  L452 InlineAdminFormSet.total_form_count(self)
    called by: SimpleTestCase.assertFormsetError
  L264 AdminReadonlyField.contents(self)
  L514 InlineAdminForm.pk_field(self)
  L488 InlineAdminForm.__iter__(self)
[#3] django/forms/forms.py
  L424 BaseForm.full_clean(self)
    called by: BaseFormSet.management_form
  L75 BaseForm.__init__(self, data=None, files=None, auto_id='id_%s', prefix=None, initial=None, error_class=ErrorList, label_suffix=None, empty_permitted=False, field_order=None, use_required_attribute=None, renderer=None)
  L356 BaseForm.non_field_errors(self)
[#4] django/forms/models.py
  L333 BaseModelForm.__init__(self, data=None, files=None, auto_id='id_%s', prefix=None, initial=None, error_class=ErrorList, label_suffix=None, empty_permitted=False, instance=None, use_required_attribute=None, renderer=None)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L999 modelformset_factory(model, form=ModelForm, formfield_callback=None, formset=BaseModelFormSet, extra=1, can_delete=False, can_order=False, max_num=None, fields=None, exclude=None, widgets=None, validate_max=False, localized_fields=None, labels=None, help_texts=None, error_messages=None, min_num=None, validate_min=False, field_classes=None, absolute_max=None, can_delete_extra=True, renderer=None, edit_only=False)
    called by: ModelAdmin.get_changelist_formset, generic_inlineformset_factory, inlineformset_factory
  L908 BaseModelFormSet.save_existing_objects(self, commit=True)
    calls: ListMixin.append, Element.append, DummyList.append
  L1260 inlineformset_factory(parent_model, model, form=ModelForm, formset=BaseInlineFormSet, fk_name=None, fields=None, exclude=None, extra=3, can_order=False, can_delete=True, max_num=None, formfield_callback=None, widgets=None, validate_max=False, localized_fields=None, labels=None, help_texts=None, error_messages=None, min_num=None, validate_min=False, field_classes=None, absolute_max=None, can_delete_extra=True, renderer=None, edit_only=False)
    calls: modelformset_factory
    called by: InlineModelAdmin.get_formset
  L379 BaseModelForm._get_validation_exclusions(self)
  L45 construct_instance(form, instance, fields=None, exclude=None)
    calls: ListMixin.append, Element.append, DummyList.append
  L681 BaseModelFormSet.initial_form_count(self)
    calls: BaseFormSet.initial_form_count
    called by: BaseModelFormSet._construct_form
    overrides: BaseFormSet.initial_form_count
  L1136 BaseInlineFormSet.save_new(self, form, commit=True)
    calls: BaseModelFormSet.save_new
    overrides: BaseModelFormSet.save_new
  L701 BaseModelFormSet._construct_form(self, i, **kwargs)
    calls: BaseFormSet._construct_form, BaseModelFormSet.initial_form_count
    overrides: BaseFormSet._construct_form
  L948 BaseModelFormSet.add_fields(self, form, index)
    calls: BaseInlineFormSet.add_fields
    called by: BaseInlineFormSet.add_fields
  L1109 BaseInlineFormSet._construct_form(self, i, **kwargs)
    calls: BaseFormSet._construct_form, BaseModelFormSet._construct_form
    called by: BaseModelFormSet._construct_form
  L1143 BaseInlineFormSet.add_fields(self, form, index)
    calls: BaseModelFormSet.add_fields
    called by: BaseModelFormSet.add_fields
    overrides: BaseModelFormSet.add_fields
  L1073 BaseInlineFormSet.__init__(self, data=None, files=None, instance=None, save_as_new=False, prefix=None, queryset=None, **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
  L556 modelform_factory(model, form=ModelForm, fields=None, exclude=None, formfield_callback=None, widgets=None, localized_fields=None, labels=None, help_texts=None, error_messages=None, field_classes=None)
    called by: modelformset_factory, ModelFormMixin.get_form_class, ModelAdmin.get_changelist_form
  L754 BaseModelFormSet.save_new(self, form, commit=True)
    called by: BaseInlineFormSet.save_new
[#5] django/contrib/admin/options.py
  L1256 ModelAdmin.render_change_form(self, request, context, add=False, change=False, form_url='', obj=None)
    calls: BaseFormSet.is_multipart, BaseStorage.update
    called by: ModelAdmin._changeform_view
  L1914 ModelAdmin.changelist_view(self, request, extra_context=None)
    calls: ModelAdmin.get_changelist_formset, ModelAdmin.save_related, BaseFormSet.is_valid
  L885 ModelAdmin.get_changelist_formset(self, request, **kwargs)
    calls: modelformset_factory, ModelAdmin.get_changelist_form
    called by: ModelAdmin.changelist_view
  L2246 ModelAdmin._create_formsets(self, request, obj, change)
    calls: ListMixin.append, Element.append
    called by: ModelAdmin._changeform_view
  L1244 ModelAdmin.save_related(self, request, form, formsets, change)
    calls: ModelAdmin.save_formset
    called by: ModelAdmin.changelist_view, ModelAdmin._changeform_view
  L1238 ModelAdmin.save_formset(self, request, form, formset, change)
    called by: ModelAdmin.save_related
  L1748 ModelAdmin._changeform_view(self, request, object_id, form_url, extra_context)
    calls: ModelAdmin.render_change_form, ModelAdmin._create_formsets, ModelAdmin.save_related
  L870 ModelAdmin.get_changelist_form(self, request, **kwargs)
    calls: modelform_factory
    called by: ModelAdmin.get_changelist_formset
  L2341 InlineModelAdmin.get_formset(self, request, obj=None, **kwargs)
    calls: inlineformset_factory, BaseFormSet.is_valid
    called by: InlineModelAdmin._get_form_for_get_fields
  L760 ModelAdmin.get_form(self, request, obj=None, change=False, **kwargs)
    called by: ModelAdmin._changeform_view, ProcessFormView.post, BaseDeleteView.post
  L2435 InlineModelAdmin._get_form_for_get_fields(self, request, obj=None)
    calls: InlineModelAdmin.get_formset
  L1654 ModelAdmin.render_delete_form(self, request, context)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L1215 ModelAdmin.save_form(self, request, form, change)
    called by: ModelAdmin.changelist_view, ModelAdmin._changeform_view
  L1887 ModelAdmin.change_view(self, request, object_id, form_url='', extra_context=None)
    calls: ModelAdmin.changeform_view
  L1884 ModelAdmin.add_view(self, request, form_url='', extra_context=None)
    calls: ModelAdmin.changeform_view
  L1744 ModelAdmin.changeform_view(self, request, object_id=None, form_url='', extra_context=None)
    calls: ModelAdmin._changeform_view
    called by: ModelAdmin.change_view, ModelAdmin.add_view
[#6] django/contrib/contenttypes/forms.py
  L77 generic_inlineformset_factory(model, form=ModelForm, formset=BaseGenericInlineFormSet, ct_field='content_type', fk_field='object_id', fields=None, exclude=None, extra=3, can_order=False, can_delete=True, max_num=None, formfield_callback=None, validate_max=False, for_concrete_model=True, min_num=None, validate_min=False, absolute_max=None, can_delete_extra=True)
    calls: modelformset_factory
    called by: GenericInlineModelAdmin.get_formset
[#7] django/test/testcases.py
  L743 SimpleTestCase.assertFormsetError(self, formset, form_index, field, errors, msg_prefix='')
    calls: BaseFormSet.non_form_errors, InlineAdminFormSet.non_form_errors, InlineAdminFormSet.total_form_count
  L209 _AssertFormErrorDeprecationHelper.assertFormsetError(self, response, formset, form_index, field, errors, msg_prefix='')
  L961 SimpleTestCase.assertFieldOutput(self, fieldclass, valid, invalid, field_args=None, field_kwargs=None, empty_value='')
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L175 _AssertFormErrorDeprecationHelper.assertFormError(self, response, form, field, errors, msg_prefix='')
  L716 SimpleTestCase.assertFormError(self, form, field, errors, msg_prefix='')
[#8] django/contrib/admin/checks.py
  L1311 InlineModelAdminChecks._check_formset(self, obj)
[#9] django/views/generic/edit.py
  L83 ModelFormMixin.get_form_class(self)
    calls: modelform_factory
  L146 ProcessFormView.post(self, request, *args, **kwargs)
    calls: ModelAdmin.get_form, PasswordResetView.form_valid, FormMixin.get_form
  L142 ProcessFormView.get(self, request, *args, **kwargs)
  L270 BaseDeleteView.post(self, request, *args, **kwargs)
    calls: ModelAdmin.get_form, FormMixin.get_form, BaseFormSet.is_valid
  L35 FormMixin.get_form(self, form_class=None)
    called by: ProcessFormView.post, BaseDeleteView.post, FormMixin.get_context_data
  L71 FormMixin.get_context_data(self, **kwargs)
    calls: FormMixin.get_form
    called by: FormMixin.form_invalid
  L67 FormMixin.form_invalid(self, form)
    calls: FormMixin.get_context_data
    called by: ProcessFormView.post, BaseDeleteView.post
  L41 FormMixin.get_form_kwargs(self)
    called by: FormMixin.get_form, LoginView.get_form_kwargs, PasswordChangeView.get_form_kwargs
  L112 ModelFormMixin.get_form_kwargs(self)
    calls: BaseFormSet.get_form_kwargs, LoginView.get_form_kwargs
    called by: LoginView.get_form_kwargs
  L133 ModelFormMixin.form_valid(self, form)
    calls: PasswordResetView.form_valid
    called by: PasswordResetView.form_valid, ProcessFormView.post
[#10] django/conf/urls/static.py
  L10 static(prefix, view=serve, **kwargs)
[#11] django/contrib/contenttypes/admin.py
  L98 GenericInlineModelAdmin.get_formset(self, request, obj=None, **kwargs)
    calls: generic_inlineformset_factory
    overrides: InlineModelAdmin.get_formset
[#12] django/contrib/admin/sites.py
  L406 AdminSite.login(self, request, extra_context=None)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L342 AdminSite.password_change(self, request, extra_context=None)
  L205 AdminSite.admin_view(self, view, cacheable=False)
[#13] django/views/generic/list.py
  L153 BaseListView.get(self, request, *args, **kwargs)
[#14] django/contrib/admin/templatetags/admin_list.py
  L195 items_for_result(cl, result, form)
    calls: ListMixin.append, Element.append
    called by: results
  L315 result_hidden_fields(cl)
  L306 results(cl)
    calls: items_for_result
[#15] django/db/models/fields/__init__.py
  L1007 Field.formfield(self, form_class=None, choices_form_class=None, **kwargs)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L1201 CharField.formfield(self, **kwargs)
    calls: BaseStorage.update, SessionBase.update
    overrides: Field.formfield
[#16] django/contrib/auth/views.py
  L244 PasswordResetView.form_valid(self, form)
    calls: PasswordResetConfirmView.form_valid
    called by: ProcessFormView.post, PasswordResetConfirmView.form_valid
  L102 LoginView.get_form_kwargs(self)
    calls: BaseFormSet.get_form_kwargs, PasswordChangeView.get_form_kwargs
    called by: PasswordChangeView.get_form_kwargs
  L375 PasswordChangeView.get_form_kwargs(self)
    calls: BaseFormSet.get_form_kwargs, LoginView.get_form_kwargs
    called by: LoginView.get_form_kwargs
  L331 PasswordResetConfirmView.form_valid(self, form)
    calls: PasswordResetView.form_valid
    called by: PasswordResetView.form_valid, ProcessFormView.post
  L326 PasswordResetConfirmView.get_form_kwargs(self)
    calls: BaseFormSet.get_form_kwargs, LoginView.get_form_kwargs
    called by: LoginView.get_form_kwargs
[#17] django/dispatch/dispatcher.py
  L283 receiver(signal, **kwargs)
[#18] django/test/client.py
  L242 encode_multipart(boundary, data)
[#19] django/contrib/auth/admin.py
  L150 UserAdmin.user_change_password(self, request, id, form_url='')
    calls: BaseFormSet.is_valid, construct_change_message
  L117 UserAdmin.add_view(self, request, form_url='', extra_context=None)
    overrides: ModelAdmin.add_view
[#20] django/contrib/admin/utils.py
  L521 construct_change_message(form, formsets, add)
    calls: ListMixin.append, Element.append
    called by: UserAdmin.user_change_password
[#21] django/forms/boundfield.py
  L76 BoundField.errors(self)
  L230 BoundField.auto_id(self)
[#22] django/contrib/admin/templatetags/admin_modify.py
  L11 prepopulated_fields_js(context)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
[#23] django/contrib/messages/storage/base.py
  [bridge] L123 BaseStorage.update(self, response)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
[#24] django/contrib/sessions/backends/base.py
  [bridge] L115 SessionBase.update(self, dict_)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
[#25] django/core/serializers/base.py
  [bridge] L79 ProgressBar.update(self, count)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
[#26] django/db/models/query.py
  [bridge] L1172 QuerySet.update(self, **kwargs)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
[#27] django/template/context.py
  [bridge] L162 Context.update(self, other_dict)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
[#28] django/utils/datastructures.py
  [bridge] L198 MultiValueDict.update(self, *args, **kwargs)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
[#29] django/utils/translation/trans_real.py
  [bridge] L98 TranslationCatalog.update(self, trans)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
[#30] django/contrib/gis/geos/mutable_list.py
  [bridge] L187 ListMixin.append(self, val)
    called by: ModelAdmin._create_formsets, BaseModelFormSet.save_existing_objects, InlineModelAdmin.get_formset
[#31] django/test/html.py
  [bridge] L74 Element.append(self, element)
    called by: ModelAdmin._create_formsets, BaseModelFormSet.save_existing_objects, InlineModelAdmin.get_formset
[#32] django/test/runner.py
  [bridge] L134 DummyList.append(self, item)
    called by: ModelAdmin._create_formsets, BaseModelFormSet.save_existing_objects, InlineModelAdmin.get_formset
```

## Pure 10k model response

```text
REASONING: The issue arises because the `empty_permitted` parameter is being passed to `BaseFormSet.empty_form`, which is not intended to accept this parameter. This leads to a `KeyError` when trying to access `empty_permitted` in the `empty_form`'s `__init__` method.

FILES:
django/forms/formsets.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Rendering empty_form crashes when empty_permitted is passed to form_kwargs
Description
	
Issue
When explicitly setting form_kwargs = {'empty_permitted':True} or form_kwargs = {'empty_permitted':False} , a KeyError occurs when rendering a template that uses a formset's empty_form.
Expected Behavior
empty_permitted is ignored for formset.empty_form since empty_permitted is irrelevant for empty_form, as empty_form is not meant to be used to pass data and therefore does not need to be validated.
Steps to Reproduce
# views.py
from django.shortcuts import render
from .models import MyModel
def test_view(request):
	context = {}
	ff = modelformset_factory(MyModel, fields = ['a_field'])
	context['formset'] = ff(
		queryset = MyModel.objects.none(),
		form_kwargs = {'empty_permitted':True} # or form_kwargs = {'empty_permitted':False}
	)
	return render(request, 'my_app/my_model_formset.html', context)
# urls.py
from django.urls import path, include
from .views import test_view
urlpatterns = [
	path('test', test_view)
]
# my_model_formset.html
{% extends "my_app/base.html" %}
{% block content %}
<form id="my-form" method="post">
 {% csrf_token %}
 {{ formset }}
 <input type="submit" value="Save">
</form>
{{ formset.empty_form }}
{% endblock %}

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
django/forms/formsets.py
  L259 BaseFormSet.empty_form(self)
    calls: BaseFormSet.get_form_kwargs
  L219 BaseFormSet._construct_form(self, i, **kwargs)
    calls: BaseFormSet.initial_form_count
    called by: BaseModelFormSet._construct_form, BaseInlineFormSet._construct_form
  L210 BaseFormSet.get_form_kwargs(self, index)
    called by: BaseFormSet.empty_form, LoginView.get_form_kwargs, PasswordChangeView.get_form_kwargs
  L515 BaseFormSet.media(self)
  L504 BaseFormSet.is_multipart(self)
    called by: ModelAdmin.render_change_form
  L351 BaseFormSet.non_form_errors(self)
    called by: SimpleTestCase.assertFormsetError, AdminErrorList.__init__, BaseFormSet.is_valid
  L83 BaseFormSet.__init__(self, data=None, files=None, auto_id='id_%s', prefix=None, initial=None, error_class=ErrorList, form_kwargs=None, error_messages=None)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L463 BaseFormSet.clean(self)
    called by: BaseFormSet.full_clean
  L531 formset_factory(form, formset=BaseFormSet, extra=1, can_order=False, can_delete=False, max_num=None, validate_max=False, min_num=None, validate_min=False, absolute_max=None, can_delete_extra=True, renderer=None)
    called by: modelformset_factory
  L378 BaseFormSet.is_valid(self)
    calls: BaseFormSet.non_form_errors
    called by: ModelAdmin.changelist_view, ModelAdmin._changeform_view
  L395 BaseFormSet.full_clean(self)
    calls: BaseFormSet.clean, BaseFormSet.is_valid
    called by: BaseFormSet.non_form_errors
  L527 BaseFormSet.get_context(self)
  L147 BaseFormSet.management_form(self)
    calls: BaseForm.full_clean, BaseFormSet.full_clean, BaseFormSet.initial_form_count
  L368 BaseFormSet.total_error_count(self)
    calls: BaseFormSet.non_form_errors
  L192 BaseFormSet.initial_form_count(self)
    called by: BaseFormSet._construct_form, BaseModelFormSet.initial_form_count, BaseFormSet.full_clean
django/contrib/admin/helpers.py
  L382 InlineAdminFormSet.fields(self)
  L339 InlineAdminFormSet.__iter__(self)
  L468 InlineAdminForm.__init__(self, formset, form, fieldsets, prepopulated_fields, original, readonly_fields=None, model_admin=None, view_on_site_url=None)
  L199 AdminReadonlyField.__init__(self, form, field, is_first, model_admin=None)
  L547 AdminErrorList.__init__(self, form, inline_formsets)
    calls: BaseFormSet.non_form_errors, InlineAdminFormSet.non_form_errors
  L444 InlineAdminFormSet.non_form_errors(self)
    calls: BaseFormSet.non_form_errors
    called by: SimpleTestCase.assertFormsetError, AdminErrorList.__init__
  L452 InlineAdminFormSet.total_form_count(self)
    called by: SimpleTestCase.assertFormsetError
  L264 AdminReadonlyField.contents(self)
  L514 InlineAdminForm.pk_field(self)
  L488 InlineAdminForm.__iter__(self)
django/forms/forms.py
  L424 BaseForm.full_clean(self)
    called by: BaseFormSet.management_form
  L75 BaseForm.__init__(self, data=None, files=None, auto_id='id_%s', prefix=None, initial=None, error_class=ErrorList, label_suffix=None, empty_permitted=False, field_order=None, use_required_attribute=None, renderer=None)
  L356 BaseForm.non_field_errors(self)
django/forms/models.py
  L333 BaseModelForm.__init__(self, data=None, files=None, auto_id='id_%s', prefix=None, initial=None, error_class=ErrorList, label_suffix=None, empty_permitted=False, instance=None, use_required_attribute=None, renderer=None)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L999 modelformset_factory(model, form=ModelForm, formfield_callback=None, formset=BaseModelFormSet, extra=1, can_delete=False, can_order=False, max_num=None, fields=None, exclude=None, widgets=None, validate_max=False, localized_fields=None, labels=None, help_texts=None, error_messages=None, min_num=None, validate_min=False, field_classes=None, absolute_max=None, can_delete_extra=True, renderer=None, edit_only=False)
    called by: ModelAdmin.get_changelist_formset, generic_inlineformset_factory, inlineformset_factory
  L908 BaseModelFormSet.save_existing_objects(self, commit=True)
    calls: ListMixin.append, Element.append, DummyList.append
  L1260 inlineformset_factory(parent_model, model, form=ModelForm, formset=BaseInlineFormSet, fk_name=None, fields=None, exclude=None, extra=3, can_order=False, can_delete=True, max_num=None, formfield_callback=None, widgets=None, validate_max=False, localized_fields=None, labels=None, help_texts=None, error_messages=None, min_num=None, validate_min=False, field_classes=None, absolute_max=None, can_delete_extra=True, renderer=None, edit_only=False)
    calls: modelformset_factory
    called by: InlineModelAdmin.get_formset
  L379 BaseModelForm._get_validation_exclusions(self)
  L45 construct_instance(form, instance, fields=None, exclude=None)
    calls: ListMixin.append, Element.append, DummyList.append
  L681 BaseModelFormSet.initial_form_count(self)
    calls: BaseFormSet.initial_form_count
    called by: BaseModelFormSet._construct_form
    overrides: BaseFormSet.initial_form_count
  L1136 BaseInlineFormSet.save_new(self, form, commit=True)
    calls: BaseModelFormSet.save_new
    overrides: BaseModelFormSet.save_new
  L701 BaseModelFormSet._construct_form(self, i, **kwargs)
    calls: BaseFormSet._construct_form, BaseModelFormSet.initial_form_count
    overrides: BaseFormSet._construct_form
  L948 BaseModelFormSet.add_fields(self, form, index)
    calls: BaseInlineFormSet.add_fields
    called by: BaseInlineFormSet.add_fields
  L1109 BaseInlineFormSet._construct_form(self, i, **kwargs)
    calls: BaseFormSet._construct_form, BaseModelFormSet._construct_form
    called by: BaseModelFormSet._construct_form
  L1143 BaseInlineFormSet.add_fields(self, form, index)
    calls: BaseModelFormSet.add_fields
    called by: BaseModelFormSet.add_fields
    overrides: BaseModelFormSet.add_fields
  L1073 BaseInlineFormSet.__init__(self, data=None, files=None, instance=None, save_as_new=False, prefix=None, queryset=None, **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
  L556 modelform_factory(model, form=ModelForm, fields=None, exclude=None, formfield_callback=None, widgets=None, localized_fields=None, labels=None, help_texts=None, error_messages=None, field_classes=None)
    called by: modelformset_factory, ModelFormMixin.get_form_class, ModelAdmin.get_changelist_form
  L754 BaseModelFormSet.save_new(self, form, commit=True)
    called by: BaseInlineFormSet.save_new
django/contrib/admin/options.py
  L1256 ModelAdmin.render_change_form(self, request, context, add=False, change=False, form_url='', obj=None)
    calls: BaseFormSet.is_multipart, BaseStorage.update
    called by: ModelAdmin._changeform_view
  L1914 ModelAdmin.changelist_view(self, request, extra_context=None)
    calls: ModelAdmin.get_changelist_formset, ModelAdmin.save_related, BaseFormSet.is_valid
  L885 ModelAdmin.get_changelist_formset(self, request, **kwargs)
    calls: modelformset_factory, ModelAdmin.get_changelist_form
    called by: ModelAdmin.changelist_view
  L2246 ModelAdmin._create_formsets(self, request, obj, change)
    calls: ListMixin.append, Element.append
    called by: ModelAdmin._changeform_view
  L1244 ModelAdmin.save_related(self, request, form, formsets, change)
    calls: ModelAdmin.save_formset
    called by: ModelAdmin.changelist_view, ModelAdmin._changeform_view
  L1238 ModelAdmin.save_formset(self, request, form, formset, change)
    called by: ModelAdmin.save_related
  L1748 ModelAdmin._changeform_view(self, request, object_id, form_url, extra_context)
    calls: ModelAdmin.render_change_form, ModelAdmin._create_formsets, ModelAdmin.save_related
  L870 ModelAdmin.get_changelist_form(self, request, **kwargs)
    calls: modelform_factory
    called by: ModelAdmin.get_changelist_formset
  L2341 InlineModelAdmin.get_formset(self, request, obj=None, **kwargs)
    calls: inlineformset_factory, BaseFormSet.is_valid
    called by: InlineModelAdmin._get_form_for_get_fields
  L760 ModelAdmin.get_form(self, request, obj=None, change=False, **kwargs)
    called by: ModelAdmin._changeform_view, ProcessFormView.post, BaseDeleteView.post
  L2435 InlineModelAdmin._get_form_for_get_fields(self, request, obj=None)
    calls: InlineModelAdmin.get_formset
  L1654 ModelAdmin.render_delete_form(self, request, context)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L1215 ModelAdmin.save_form(self, request, form, change)
    called by: ModelAdmin.changelist_view, ModelAdmin._changeform_view
  L1887 ModelAdmin.change_view(self, request, object_id, form_url='', extra_context=None)
    calls: ModelAdmin.changeform_view
  L1884 ModelAdmin.add_view(self, request, form_url='', extra_context=None)
    calls: ModelAdmin.changeform_view
  L1744 ModelAdmin.changeform_view(self, request, object_id=None, form_url='', extra_context=None)
    calls: ModelAdmin._changeform_view
    called by: ModelAdmin.change_view, ModelAdmin.add_view
django/contrib/contenttypes/forms.py
  L77 generic_inlineformset_factory(model, form=ModelForm, formset=BaseGenericInlineFormSet, ct_field='content_type', fk_field='object_id', fields=None, exclude=None, extra=3, can_order=False, can_delete=True, max_num=None, formfield_callback=None, validate_max=False, for_concrete_model=True, min_num=None, validate_min=False, absolute_max=None, can_delete_extra=True)
    calls: modelformset_factory
    called by: GenericInlineModelAdmin.get_formset
django/test/testcases.py
  L743 SimpleTestCase.assertFormsetError(self, formset, form_index, field, errors, msg_prefix='')
    calls: BaseFormSet.non_form_errors, InlineAdminFormSet.non_form_errors, InlineAdminFormSet.total_form_count
  L209 _AssertFormErrorDeprecationHelper.assertFormsetError(self, response, formset, form_index, field, errors, msg_prefix='')
  L961 SimpleTestCase.assertFieldOutput(self, fieldclass, valid, invalid, field_args=None, field_kwargs=None, empty_value='')
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L175 _AssertFormErrorDeprecationHelper.assertFormError(self, response, form, field, errors, msg_prefix='')
  L716 SimpleTestCase.assertFormError(self, form, field, errors, msg_prefix='')
django/contrib/admin/checks.py
  L1311 InlineModelAdminChecks._check_formset(self, obj)
django/views/generic/edit.py
  L83 ModelFormMixin.get_form_class(self)
    calls: modelform_factory
  L146 ProcessFormView.post(self, request, *args, **kwargs)
    calls: ModelAdmin.get_form, PasswordResetView.form_valid, FormMixin.get_form
  L142 ProcessFormView.get(self, request, *args, **kwargs)
  L270 BaseDeleteView.post(self, request, *args, **kwargs)
    calls: ModelAdmin.get_form, FormMixin.get_form, BaseFormSet.is_valid
  L35 FormMixin.get_form(self, form_class=None)
    called by: ProcessFormView.post, BaseDeleteView.post, FormMixin.get_context_data
  L71 FormMixin.get_context_data(self, **kwargs)
    calls: FormMixin.get_form
    called by: FormMixin.form_invalid
  L67 FormMixin.form_invalid(self, form)
    calls: FormMixin.get_context_data
    called by: ProcessFormView.post, BaseDeleteView.post
  L41 FormMixin.get_form_kwargs(self)
    called by: FormMixin.get_form, LoginView.get_form_kwargs, PasswordChangeView.get_form_kwargs
  L112 ModelFormMixin.get_form_kwargs(self)
    calls: BaseFormSet.get_form_kwargs, LoginView.get_form_kwargs
    called by: LoginView.get_form_kwargs
  L133 ModelFormMixin.form_valid(self, form)
    calls: PasswordResetView.form_valid
    called by: PasswordResetView.form_valid, ProcessFormView.post
django/conf/urls/static.py
  L10 static(prefix, view=serve, **kwargs)
django/contrib/contenttypes/admin.py
  L98 GenericInlineModelAdmin.get_formset(self, request, obj=None, **kwargs)
    calls: generic_inlineformset_factory
    overrides: InlineModelAdmin.get_formset
django/contrib/admin/sites.py
  L406 AdminSite.login(self, request, extra_context=None)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L342 AdminSite.password_change(self, request, extra_context=None)
  L205 AdminSite.admin_view(self, view, cacheable=False)
django/views/generic/list.py
  L153 BaseListView.get(self, request, *args, **kwargs)
django/contrib/admin/templatetags/admin_list.py
  L195 items_for_result(cl, result, form)
    calls: ListMixin.append, Element.append
    called by: results
  L315 result_hidden_fields(cl)
  L306 results(cl)
    calls: items_for_result
django/db/models/fields/__init__.py
  L1007 Field.formfield(self, form_class=None, choices_form_class=None, **kwargs)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
  L1201 CharField.formfield(self, **kwargs)
    calls: BaseStorage.update, SessionBase.update
    overrides: Field.formfield
django/contrib/auth/views.py
  L244 PasswordResetView.form_valid(self, form)
    calls: PasswordResetConfirmView.form_valid
    called by: ProcessFormView.post, PasswordResetConfirmView.form_valid
  L102 LoginView.get_form_kwargs(self)
    calls: BaseFormSet.get_form_kwargs, PasswordChangeView.get_form_kwargs
    called by: PasswordChangeView.get_form_kwargs
  L375 PasswordChangeView.get_form_kwargs(self)
    calls: BaseFormSet.get_form_kwargs, LoginView.get_form_kwargs
    called by: LoginView.get_form_kwargs
  L331 PasswordResetConfirmView.form_valid(self, form)
    calls: PasswordResetView.form_valid
    called by: PasswordResetView.form_valid, ProcessFormView.post
  L326 PasswordResetConfirmView.get_form_kwargs(self)
    calls: BaseFormSet.get_form_kwargs, LoginView.get_form_kwargs
    called by: LoginView.get_form_kwargs
django/dispatch/dispatcher.py
  L283 receiver(signal, **kwargs)
django/test/client.py
  L242 encode_multipart(boundary, data)
django/contrib/auth/admin.py
  L150 UserAdmin.user_change_password(self, request, id, form_url='')
    calls: BaseFormSet.is_valid, construct_change_message
  L117 UserAdmin.add_view(self, request, form_url='', extra_context=None)
    overrides: ModelAdmin.add_view
django/contrib/admin/utils.py
  L521 construct_change_message(form, formsets, add)
    calls: ListMixin.append, Element.append
    called by: UserAdmin.user_change_password
django/forms/boundfield.py
  L76 BoundField.errors(self)
  L230 BoundField.auto_id(self)
django/contrib/admin/templatetags/admin_modify.py
  L11 prepopulated_fields_js(context)
    calls: BaseStorage.update, SessionBase.update, ProgressBar.update
django/contrib/messages/storage/base.py
  [bridge] L123 BaseStorage.update(self, response)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
django/contrib/sessions/backends/base.py
  [bridge] L115 SessionBase.update(self, dict_)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
django/core/serializers/base.py
  [bridge] L79 ProgressBar.update(self, count)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
django/db/models/query.py
  [bridge] L1172 QuerySet.update(self, **kwargs)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
django/template/context.py
  [bridge] L162 Context.update(self, other_dict)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
django/utils/datastructures.py
  [bridge] L198 MultiValueDict.update(self, *args, **kwargs)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
django/utils/translation/trans_real.py
  [bridge] L98 TranslationCatalog.update(self, trans)
    called by: BaseFormSet._construct_form, BaseModelForm.__init__, ModelAdmin.render_change_form
django/contrib/gis/geos/mutable_list.py
  [bridge] L187 ListMixin.append(self, val)
    called by: ModelAdmin._create_formsets, BaseModelFormSet.save_existing_objects, InlineModelAdmin.get_formset
django/test/html.py
  [bridge] L74 Element.append(self, element)
    called by: ModelAdmin._create_formsets, BaseModelFormSet.save_existing_objects, InlineModelAdmin.get_formset
django/test/runner.py
  [bridge] L134 DummyList.append(self, item)
    called by: ModelAdmin._create_formsets, BaseModelFormSet.save_existing_objects, InlineModelAdmin.get_formset
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
