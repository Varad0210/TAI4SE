# django__django-15781 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `django/core/management/base.py` |
| Gold in BM25 view | ✅ #1 of 75 files |
| View tokens | 2635 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `django/core/management/formatters.py`, `django/core/management/__init__.py`, `django/core/management/base.py` (+1) |
| SWE-agent `none` | ✅ | submitted | 11 | `django/core/management/base.py` |
| SWE-agent `mask` | ✅ | submitted | 8 | `django/core/management/base.py` |
| SWE-agent `custom` | ✅ | submitted | 17 | `django/core/management/base.py` |

## Issue

```text
Customizable management command formatters.
Description
	
With code like:
class Command(BaseCommand):
	help = '''
	Import a contract from tzkt.
	Example usage:
		./manage.py tzkt_import 'Tezos Mainnet' KT1HTDtMBRCKoNHjfWEEvXneGQpCfPAt6BRe
	'''
Help output is:
$ ./manage.py help tzkt_import
usage: manage.py tzkt_import [-h] [--api API] [--version] [-v {0,1,2,3}] [--settings SETTINGS]
							 [--pythonpath PYTHONPATH] [--traceback] [--no-color] [--force-color]
							 [--skip-checks]
							 blockchain target
Import a contract from tzkt Example usage: ./manage.py tzkt_import 'Tezos Mainnet'
KT1HTDtMBRCKoNHjfWEEvXneGQpCfPAt6BRe
positional arguments:
 blockchain			Name of the blockchain to import into
 target				Id of the contract to import
When that was expected:
$ ./manage.py help tzkt_import
usage: manage.py tzkt_import [-h] [--api API] [--version] [-v {0,1,2,3}] [--settings SETTINGS]
							 [--pythonpath PYTHONPATH] [--traceback] [--no-color] [--force-color]
							 [--skip-checks]
							 blockchain target
Import a contract from tzkt 
Example usage: 
	./manage.py tzkt_import 'Tezos Mainnet' KT1HTDtMBRCKoNHjfWEEvXneGQpCfPAt6BRe
positional arguments:
 blockchain			Name of the blockchain to import into
 target				Id of the contract to import

```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/core/management/base.py  ◀ GOLD
  L284 BaseCommand.create_parser(self, prog_name, subcommand, **kwargs)  ◀ GOLD
    called by: ManagementUtility.execute, BaseCommand.print_help, BaseCommand.run_from_argv  ◀ GOLD
  L377 BaseCommand.print_help(self, prog_name, subcommand)  ◀ GOLD
    calls: BaseCommand.create_parser  ◀ GOLD
    called by: ManagementUtility.execute  ◀ GOLD
  L421 BaseCommand.execute(self, *args, **options)  ◀ GOLD
    calls: WKBWriter.write, BaseCommand.check_migrations  ◀ GOLD
    called by: BaseCommand.run_from_argv  ◀ GOLD
  L260 BaseCommand.__init__(self, stdout=None, stderr=None, no_color=False, force_color=False)  ◀ GOLD
    calls: color_style  ◀ GOLD
  L556 BaseCommand.check_migrations(self)  ◀ GOLD
    calls: WKBWriter.write  ◀ GOLD
    called by: BaseCommand.execute, Command.inner_run  ◀ GOLD
  L385 BaseCommand.run_from_argv(self, argv)  ◀ GOLD
    calls: BaseCommand.create_parser, BaseCommand.execute  ◀ GOLD
    called by: ManagementUtility.execute  ◀ GOLD
  L618 AppCommand.handle(self, *app_labels, **options)  ◀ GOLD
    calls: Query.join, join, ListMixin.append  ◀ GOLD
  L87 no_translations(handle_func)  ◀ GOLD
  L127 DjangoHelpFormatter.add_usage(self, usage, actions, *args, **kwargs)  ◀ GOLD
  [bridge] L165 OutputWrapper.write(self, msg='', style_func=None, ending=None)  ◀ GOLD
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute  ◀ GOLD
[#2] django/core/management/__init__.py
  L357 ManagementUtility.execute(self)
    calls: BaseCommand.create_parser, ManagementUtility.fetch_command, ManagementUtility.main_help_text
  L250 ManagementUtility.fetch_command(self, subcommand)
    calls: load_command_class, WKBWriter.write
    called by: ManagementUtility.execute
  L213 ManagementUtility.main_help_text(self, commands_only=False)
    calls: color_style, Query.join
    called by: ManagementUtility.execute
  L42 load_command_class(app_name, name)
    called by: ManagementUtility.fetch_command
  L282 ManagementUtility.autocomplete(self)
    calls: BaseCommand.create_parser, ManagementUtility.fetch_command
    called by: ManagementUtility.execute
[#3] django/db/migrations/writer.py
  L129 MigrationWriter.as_string(self)
    calls: Query.join, join, ListMixin.append
[#4] django/__init__.py
  L8 setup(set_prefix=True)
    called by: ManagementUtility.execute
[#5] django/db/migrations/operations/base.py
  L42 Operation.deconstruct(self)
[#6] django/contrib/gis/gdal/srs.py
  L310 SpatialReference.import_wkt(self, wkt)
  L298 SpatialReference.import_epsg(self, epsg)
  L306 SpatialReference.import_user_input(self, user_input)
  L302 SpatialReference.import_proj(self, proj)
  L314 SpatialReference.import_xml(self, xml)
[#7] django/contrib/gis/geos/geometry.py
  L30 GEOSGeometryBase.__init__(self, ptr, cls)
[#8] django/conf/urls/static.py
  L10 static(prefix, view=serve, **kwargs)
[#9] django/utils/module_loading.py
  L19 import_string(dotted_path)
    called by: get_finder, load_handler, default_storage
  L38 autodiscover_modules(*args, **kwargs)
[#10] django/test/utils.py
  L847 freeze_time(t)
[#11] django/utils/deconstruct.py
  L6 deconstructible(*args, path=None)
[#12] django/utils/text.py
  L284 phone2numeric(phone)
    calls: Query.join, join
[#13] django/contrib/staticfiles/finders.py
  L316 get_finder(import_path)
    calls: import_string
[#14] django/core/files/uploadhandler.py
  L238 load_handler(path, *args, **kwargs)
    calls: import_string
[#15] django/core/checks/messages.py
  L53 CheckMessage.is_silenced(self)
[#16] django/contrib/messages/storage/__init__.py
  L5 default_storage(request)
    calls: import_string
[#17] django/core/files/storage.py
  L418 get_storage_class(import_path=None)
    calls: import_string
[#18] django/templatetags/static.py
  L42 PrefixNode.handle_simple(cls, name)
[#19] django/template/backends/django.py
  L122 get_package_libraries(pkg)
[#20] django/contrib/gis/geos/prototypes/io.py
  L269 WKBWriter.write_hex(self, geom)
  L257 WKBWriter.write(self, geom)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
  [bridge] L195 WKTWriter.write(self, geom)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
[#21] django/core/management/commands/diffsettings.py
  L45 Command.handle(self, **options)
    calls: Query.join, join
  L15 Command.add_arguments(self, parser)
[#22] django/db/migrations/questioner.py
  L27 MigrationQuestioner.ask_initial(self, app_label)
[#23] django/db/models/fields/files.py
  L411 ImageField._check_image_library_installed(self)
[#24] django/core/management/commands/shell.py
  L57 Command.python(self, options)
  L47 Command.ipython(self, options)
  L52 Command.bpython(self, options)
  L114 Command.handle(self, **options)
[#25] django/contrib/gis/geos/libgeos.py
  L21 load_geos()
    calls: Query.join, join
[#26] django/core/management/commands/flush.py
  L31 Command.handle(self, **options)
    calls: WKBWriter.write, ContentFile.write, OutputWrapper.write
[#27] django/utils/translation/__init__.py
  L62 Trans.__getattr__(self, real_name)
[#28] django/template/library.py
  L369 import_library(name)
[#29] django/apps/config.py
  L100 AppConfig.create(cls, entry)
    calls: import_string, Query.join, join
  L62 AppConfig.default_auto_field(self)
  L262 AppConfig.import_models(self)
  L16 AppConfig.__init__(self, app_name, app_module)
[#30] django/db/backends/base/creation.py
  L32 BaseDatabaseCreation.create_test_db(self, verbosity=1, autoclobber=False, serialize=True, keepdb=False)
    calls: BaseDatabaseCreation.mark_expected_failures_and_skips
  L327 BaseDatabaseCreation.mark_expected_failures_and_skips(self)
    calls: import_string
    called by: BaseDatabaseCreation.create_test_db
[#31] django/contrib/admin/checks.py
  L29 _contains_subclass(class_path, candidate_paths)
    calls: import_string
[#32] django/contrib/gis/geos/polygon.py
  L10 Polygon.__init__(self, *args, **kwargs)
[#33] django/template/defaulttags.py
  L118 DebugNode.render(self, context)
    calls: Query.join, join, ListMixin.append
[#34] django/core/management/commands/runserver.py
  L39 Command.add_arguments(self, parser)
  L122 Command.inner_run(self, *args, **options)
    calls: WKBWriter.write, BaseCommand.check_migrations, ContentFile.write
[#35] django/template/context_processors.py
  L58 i18n(request)
[#36] django/contrib/admindocs/views.py
  L168 ViewDetailView._get_view_func(view)
[#37] django/core/validators.py
  L580 get_available_image_extensions()
[#38] django/core/checks/security/csrf.py
  L46 check_csrf_failure_view(app_configs, **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
[#39] django/db/migrations/serializer.py
  L277 SettingsReferenceSerializer.serialize(self)
  L97 DeconstructableSerializer._serialize_path(path)
[#40] django/core/management/commands/sqlmigrate.py
  L33 Command.execute(self, *args, **options)
    overrides: BaseCommand.execute
[#41] django/utils/version.py
  L52 get_complete_version(version=None)
  L106 get_version_tuple(version)
    calls: ListMixin.append, Element.append, DummyList.append
[#42] django/core/management/commands/testserver.py
  L11 Command.add_arguments(self, parser)
[#43] django/template/engine.py
  L87 Engine.get_default()
[#44] docs/_ext/djangodocs.py
  L301 ConsoleDirective.run(self)
    calls: Query.join, join, ListMixin.append
[#45] django/db/utils.py
  L103 load_backend(backend_name)
    calls: Query.join, join
[#46] django/core/management/color.py
  L21 supports_color()
    called by: color_style
  L107 color_style(force_color=False)
    called by: ManagementUtility.main_help_text, BaseCommand.execute, BaseCommand.__init__
[#47] django/test/selenium.py
  L70 SeleniumTestCaseBase.import_options(cls, browser)
    calls: import_string
  L66 SeleniumTestCaseBase.import_webdriver(cls, browser)
    calls: import_string
    called by: SeleniumTestCaseBase.create_webdriver
  L88 SeleniumTestCaseBase.create_webdriver(self)
    calls: SeleniumTestCaseBase.import_webdriver
[#48] django/contrib/sessions/management/commands/clearsessions.py
  L13 Command.handle(self, **options)
[#49] django/core/servers/basehttp.py
  L27 get_internal_wsgi_application()
    calls: import_string
[#50] django/contrib/sessions/backends/db.py
  L19 SessionStore.get_model_class(cls)
[#51] django/contrib/gis/db/backends/postgis/operations.py
  L178 PostGISOperations.spatial_version(self)
[#52] django/utils/translation/reloader.py
  L9 watch_for_translation_changes(sender, **kwargs)
[#53] django/template/defaultfilters.py
  L94 floatformat(text, arg=-1)
    calls: Query.join, join, ListMixin.append
  [bridge] L582 join(value, arg, autoescape=True)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, phone2numeric
[#54] django/utils/functional.py
  L26 cached_property.__init__(self, func, name=None)
[#55] django/utils/autoreload.py
  L221 get_child_arguments()
[#56] django/contrib/admin/sites.py
  L252 AdminSite.get_urls(self)
    calls: Query.join, join, ListMixin.append
[#57] django/utils/timezone.py
  L342 _datetime_ambiguous_or_imaginary(dt, tz)
[#58] django/core/management/templates.py
  L42 TemplateCommand.add_arguments(self, parser)
[#59] django/core/serializers/__init__.py
  L149 _load_serializers()
[#60] django/test/signals.py
  L204 user_model_swapped(*, setting, **kwargs)
[#61] django/templatetags/l10n.py
  L42 localize_tag(parser, token)
[#62] django/contrib/admin/options.py
  L77 get_content_type_for_model(obj)
[#63] django/contrib/gis/utils/ogrinspect.py
  L58 ogrinspect(*args, **kwargs)
    calls: Query.join, join
[#64] django/urls/utils.py
  L9 get_callable(lookup_view)
[#65] django/conf/__init__.py
  L138 LazySettings._add_script_prefix(value)
[#66] django/contrib/admin/tests.py
  L50 AdminSeleniumTestCase.wait_for(self, css_selector, timeout=10)
[#67] django/contrib/sites/management.py
  L11 create_default_site(app_config, verbosity=2, interactive=True, using=DEFAULT_DB_ALIAS, apps=global_apps, **kwargs)
[#68] django/contrib/admindocs/utils.py
  L199 replace_named_groups(pattern)
[#69] django/db/models/sql/query.py
  [bridge] L1026 Query.join(self, join, reuse=None, reuse_with_filtered_relation=False)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, phone2numeric
[#70] django/contrib/gis/geos/mutable_list.py
  [bridge] L187 ListMixin.append(self, val)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, DebugNode.render
[#71] django/test/html.py
  [bridge] L74 Element.append(self, element)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, DebugNode.render
[#72] django/test/runner.py
  [bridge] L139 DummyList.append(self, item)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, DebugNode.render
[#73] django/core/files/base.py
  [bridge] L144 ContentFile.write(self, data)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
[#74] django/test/client.py
  [bridge] L89 FakePayload.write(self, content)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
[#75] django/http/response.py
  [bridge] L334 HttpResponseBase.write(self, content)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
```

## Pure 10k model response

```text
REASONING: The issue is related to the help output of the `tzkt_import` command, which includes an example usage with incorrect formatting. This suggests that the problem lies in the way the help formatter is being used or configured within the Django management system.

FILES:
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django/core/management/__init__.py
django/core/management/base.py
django/core/management/commands/tzkt_import.py
django/core/management/formatters.py
django
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Customizable management command formatters.
Description
	
With code like:
class Command(BaseCommand):
	help = '''
	Import a contract from tzkt.
	Example usage:
		./manage.py tzkt_import 'Tezos Mainnet' KT1HTDtMBRCKoNHjfWEEvXneGQpCfPAt6BRe
	'''
Help output is:
$ ./manage.py help tzkt_import
usage: manage.py tzkt_import [-h] [--api API] [--version] [-v {0,1,2,3}] [--settings SETTINGS]
							 [--pythonpath PYTHONPATH] [--traceback] [--no-color] [--force-color]
							 [--skip-checks]
							 blockchain target
Import a contract from tzkt Example usage: ./manage.py tzkt_import 'Tezos Mainnet'
KT1HTDtMBRCKoNHjfWEEvXneGQpCfPAt6BRe
positional arguments:
 blockchain			Name of the blockchain to import into
 target				Id of the contract to import
When that was expected:
$ ./manage.py help tzkt_import
usage: manage.py tzkt_import [-h] [--api API] [--version] [-v {0,1,2,3}] [--settings SETTINGS]
							 [--pythonpath PYTHONPATH] [--traceback] [--no-color] [--force-color]
							 [--skip-checks]
							 blockchain target
Import a contract from tzkt 
Example usage: 
	./manage.py tzkt_import 'Tezos Mainnet' KT1HTDtMBRCKoNHjfWEEvXneGQpCfPAt6BRe
positional arguments:
 blockchain			Name of the blockchain to import into
 target				Id of the contract to import

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
django/core/management/base.py
  L284 BaseCommand.create_parser(self, prog_name, subcommand, **kwargs)
    called by: ManagementUtility.execute, BaseCommand.print_help, BaseCommand.run_from_argv
  L377 BaseCommand.print_help(self, prog_name, subcommand)
    calls: BaseCommand.create_parser
    called by: ManagementUtility.execute
  L421 BaseCommand.execute(self, *args, **options)
    calls: WKBWriter.write, BaseCommand.check_migrations
    called by: BaseCommand.run_from_argv
  L260 BaseCommand.__init__(self, stdout=None, stderr=None, no_color=False, force_color=False)
    calls: color_style
  L556 BaseCommand.check_migrations(self)
    calls: WKBWriter.write
    called by: BaseCommand.execute, Command.inner_run
  L385 BaseCommand.run_from_argv(self, argv)
    calls: BaseCommand.create_parser, BaseCommand.execute
    called by: ManagementUtility.execute
  L618 AppCommand.handle(self, *app_labels, **options)
    calls: Query.join, join, ListMixin.append
  L87 no_translations(handle_func)
  L127 DjangoHelpFormatter.add_usage(self, usage, actions, *args, **kwargs)
  [bridge] L165 OutputWrapper.write(self, msg='', style_func=None, ending=None)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
django/core/management/__init__.py
  L357 ManagementUtility.execute(self)
    calls: BaseCommand.create_parser, ManagementUtility.fetch_command, ManagementUtility.main_help_text
  L250 ManagementUtility.fetch_command(self, subcommand)
    calls: load_command_class, WKBWriter.write
    called by: ManagementUtility.execute
  L213 ManagementUtility.main_help_text(self, commands_only=False)
    calls: color_style, Query.join
    called by: ManagementUtility.execute
  L42 load_command_class(app_name, name)
    called by: ManagementUtility.fetch_command
  L282 ManagementUtility.autocomplete(self)
    calls: BaseCommand.create_parser, ManagementUtility.fetch_command
    called by: ManagementUtility.execute
django/db/migrations/writer.py
  L129 MigrationWriter.as_string(self)
    calls: Query.join, join, ListMixin.append
django/__init__.py
  L8 setup(set_prefix=True)
    called by: ManagementUtility.execute
django/db/migrations/operations/base.py
  L42 Operation.deconstruct(self)
django/contrib/gis/gdal/srs.py
  L310 SpatialReference.import_wkt(self, wkt)
  L298 SpatialReference.import_epsg(self, epsg)
  L306 SpatialReference.import_user_input(self, user_input)
  L302 SpatialReference.import_proj(self, proj)
  L314 SpatialReference.import_xml(self, xml)
django/contrib/gis/geos/geometry.py
  L30 GEOSGeometryBase.__init__(self, ptr, cls)
django/conf/urls/static.py
  L10 static(prefix, view=serve, **kwargs)
django/utils/module_loading.py
  L19 import_string(dotted_path)
    called by: get_finder, load_handler, default_storage
  L38 autodiscover_modules(*args, **kwargs)
django/test/utils.py
  L847 freeze_time(t)
django/utils/deconstruct.py
  L6 deconstructible(*args, path=None)
django/utils/text.py
  L284 phone2numeric(phone)
    calls: Query.join, join
django/contrib/staticfiles/finders.py
  L316 get_finder(import_path)
    calls: import_string
django/core/files/uploadhandler.py
  L238 load_handler(path, *args, **kwargs)
    calls: import_string
django/core/checks/messages.py
  L53 CheckMessage.is_silenced(self)
django/contrib/messages/storage/__init__.py
  L5 default_storage(request)
    calls: import_string
django/core/files/storage.py
  L418 get_storage_class(import_path=None)
    calls: import_string
django/templatetags/static.py
  L42 PrefixNode.handle_simple(cls, name)
django/template/backends/django.py
  L122 get_package_libraries(pkg)
django/contrib/gis/geos/prototypes/io.py
  L269 WKBWriter.write_hex(self, geom)
  L257 WKBWriter.write(self, geom)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
  [bridge] L195 WKTWriter.write(self, geom)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
django/core/management/commands/diffsettings.py
  L45 Command.handle(self, **options)
    calls: Query.join, join
  L15 Command.add_arguments(self, parser)
django/db/migrations/questioner.py
  L27 MigrationQuestioner.ask_initial(self, app_label)
django/db/models/fields/files.py
  L411 ImageField._check_image_library_installed(self)
django/core/management/commands/shell.py
  L57 Command.python(self, options)
  L47 Command.ipython(self, options)
  L52 Command.bpython(self, options)
  L114 Command.handle(self, **options)
django/contrib/gis/geos/libgeos.py
  L21 load_geos()
    calls: Query.join, join
django/core/management/commands/flush.py
  L31 Command.handle(self, **options)
    calls: WKBWriter.write, ContentFile.write, OutputWrapper.write
django/utils/translation/__init__.py
  L62 Trans.__getattr__(self, real_name)
django/template/library.py
  L369 import_library(name)
django/apps/config.py
  L100 AppConfig.create(cls, entry)
    calls: import_string, Query.join, join
  L62 AppConfig.default_auto_field(self)
  L262 AppConfig.import_models(self)
  L16 AppConfig.__init__(self, app_name, app_module)
django/db/backends/base/creation.py
  L32 BaseDatabaseCreation.create_test_db(self, verbosity=1, autoclobber=False, serialize=True, keepdb=False)
    calls: BaseDatabaseCreation.mark_expected_failures_and_skips
  L327 BaseDatabaseCreation.mark_expected_failures_and_skips(self)
    calls: import_string
    called by: BaseDatabaseCreation.create_test_db
django/contrib/admin/checks.py
  L29 _contains_subclass(class_path, candidate_paths)
    calls: import_string
django/contrib/gis/geos/polygon.py
  L10 Polygon.__init__(self, *args, **kwargs)
django/template/defaulttags.py
  L118 DebugNode.render(self, context)
    calls: Query.join, join, ListMixin.append
django/core/management/commands/runserver.py
  L39 Command.add_arguments(self, parser)
  L122 Command.inner_run(self, *args, **options)
    calls: WKBWriter.write, BaseCommand.check_migrations, ContentFile.write
django/template/context_processors.py
  L58 i18n(request)
django/contrib/admindocs/views.py
  L168 ViewDetailView._get_view_func(view)
django/core/validators.py
  L580 get_available_image_extensions()
django/core/checks/security/csrf.py
  L46 check_csrf_failure_view(app_configs, **kwargs)
    calls: ListMixin.append, Element.append, DummyList.append
django/db/migrations/serializer.py
  L277 SettingsReferenceSerializer.serialize(self)
  L97 DeconstructableSerializer._serialize_path(path)
django/core/management/commands/sqlmigrate.py
  L33 Command.execute(self, *args, **options)
    overrides: BaseCommand.execute
django/utils/version.py
  L52 get_complete_version(version=None)
  L106 get_version_tuple(version)
    calls: ListMixin.append, Element.append, DummyList.append
django/core/management/commands/testserver.py
  L11 Command.add_arguments(self, parser)
django/template/engine.py
  L87 Engine.get_default()
docs/_ext/djangodocs.py
  L301 ConsoleDirective.run(self)
    calls: Query.join, join, ListMixin.append
django/db/utils.py
  L103 load_backend(backend_name)
    calls: Query.join, join
django/core/management/color.py
  L21 supports_color()
    called by: color_style
  L107 color_style(force_color=False)
    called by: ManagementUtility.main_help_text, BaseCommand.execute, BaseCommand.__init__
django/test/selenium.py
  L70 SeleniumTestCaseBase.import_options(cls, browser)
    calls: import_string
  L66 SeleniumTestCaseBase.import_webdriver(cls, browser)
    calls: import_string
    called by: SeleniumTestCaseBase.create_webdriver
  L88 SeleniumTestCaseBase.create_webdriver(self)
    calls: SeleniumTestCaseBase.import_webdriver
django/contrib/sessions/management/commands/clearsessions.py
  L13 Command.handle(self, **options)
django/core/servers/basehttp.py
  L27 get_internal_wsgi_application()
    calls: import_string
django/contrib/sessions/backends/db.py
  L19 SessionStore.get_model_class(cls)
django/contrib/gis/db/backends/postgis/operations.py
  L178 PostGISOperations.spatial_version(self)
django/utils/translation/reloader.py
  L9 watch_for_translation_changes(sender, **kwargs)
django/template/defaultfilters.py
  L94 floatformat(text, arg=-1)
    calls: Query.join, join, ListMixin.append
  [bridge] L582 join(value, arg, autoescape=True)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, phone2numeric
django/utils/functional.py
  L26 cached_property.__init__(self, func, name=None)
django/utils/autoreload.py
  L221 get_child_arguments()
django/contrib/admin/sites.py
  L252 AdminSite.get_urls(self)
    calls: Query.join, join, ListMixin.append
django/utils/timezone.py
  L342 _datetime_ambiguous_or_imaginary(dt, tz)
django/core/management/templates.py
  L42 TemplateCommand.add_arguments(self, parser)
django/core/serializers/__init__.py
  L149 _load_serializers()
django/test/signals.py
  L204 user_model_swapped(*, setting, **kwargs)
django/templatetags/l10n.py
  L42 localize_tag(parser, token)
django/contrib/admin/options.py
  L77 get_content_type_for_model(obj)
django/contrib/gis/utils/ogrinspect.py
  L58 ogrinspect(*args, **kwargs)
    calls: Query.join, join
django/urls/utils.py
  L9 get_callable(lookup_view)
django/conf/__init__.py
  L138 LazySettings._add_script_prefix(value)
django/contrib/admin/tests.py
  L50 AdminSeleniumTestCase.wait_for(self, css_selector, timeout=10)
django/contrib/sites/management.py
  L11 create_default_site(app_config, verbosity=2, interactive=True, using=DEFAULT_DB_ALIAS, apps=global_apps, **kwargs)
django/contrib/admindocs/utils.py
  L199 replace_named_groups(pattern)
django/db/models/sql/query.py
  [bridge] L1026 Query.join(self, join, reuse=None, reuse_with_filtered_relation=False)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, phone2numeric
django/contrib/gis/geos/mutable_list.py
  [bridge] L187 ListMixin.append(self, val)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, DebugNode.render
django/test/html.py
  [bridge] L74 Element.append(self, element)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, DebugNode.render
django/test/runner.py
  [bridge] L139 DummyList.append(self, item)
    called by: MigrationWriter.as_string, ManagementUtility.main_help_text, DebugNode.render
django/core/files/base.py
  [bridge] L144 ContentFile.write(self, data)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
django/test/client.py
  [bridge] L89 FakePayload.write(self, content)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
django/http/response.py
  [bridge] L334 HttpResponseBase.write(self, content)
    called by: ManagementUtility.execute, ManagementUtility.fetch_command, BaseCommand.execute
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
