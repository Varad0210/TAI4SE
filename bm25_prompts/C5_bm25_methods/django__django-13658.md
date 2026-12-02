# django__django-13658 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `django/core/management/__init__.py` |
| Gold in BM25 view | ✅ #1 of 55 files |
| View tokens | 1930 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `django/core/management/__init__.py` |
| SWE-agent `none` | ✅ | submitted | 5 | `django/core/management/__init__.py` |
| SWE-agent `mask` | ✅ | submitted | 6 | `django/core/management/__init__.py` |
| SWE-agent `custom` | ✅ | submitted | 5 | `django/core/management/__init__.py` |

## Issue

```text
ManagementUtility instantiates CommandParser without passing already-computed prog argument
Description
	
ManagementUtility ​goes to the trouble to parse the program name from the argv it's passed rather than from sys.argv: 
	def __init__(self, argv=None):
		self.argv = argv or sys.argv[:]
		self.prog_name = os.path.basename(self.argv[0])
		if self.prog_name == '__main__.py':
			self.prog_name = 'python -m django'
But then when it needs to parse --pythonpath and --settings, it ​uses the program name from sys.argv: 
		parser = CommandParser(usage='%(prog)s subcommand [options] [args]', add_help=False, allow_abbrev=False)
Above "%(prog)s" ​refers to sys.argv[0]. Instead, it should refer to self.prog_name. This can fixed as follows:
		parser = CommandParser(
			prog=self.prog_name,
			usage='%(prog)s subcommand [options] [args]',
			add_help=False,
			allow_abbrev=False)
I'm aware that execute_from_command_line is a private API, but it'd be really convenient for me if it worked properly in my weird embedded environment where sys.argv[0] is ​incorrectly None. If passing my own argv to execute_from_command_line avoided all the ensuing exceptions, I wouldn't have to modify sys.argv[0] globally as I'm doing in the meantime.

```

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/core/management/__init__.py  ◀ GOLD
  L188 ManagementUtility.__init__(self, argv=None)  ◀ GOLD
  L334 ManagementUtility.execute(self)  ◀ GOLD
  L411 execute_from_command_line(argv=None)  ◀ GOLD
  L228 ManagementUtility.fetch_command(self, subcommand)  ◀ GOLD
  L195 ManagementUtility.main_help_text(self, commands_only=False)  ◀ GOLD
  L260 ManagementUtility.autocomplete(self)  ◀ GOLD
  L78 call_command(command_name, *args, **options)  ◀ GOLD
[#2] django/core/management/base.py
  L329 BaseCommand.print_help(self, prog_name, subcommand)
  L275 BaseCommand.create_parser(self, prog_name, subcommand, **kwargs)
  L337 BaseCommand.run_from_argv(self, argv)
  L51 CommandParser.__init__(self, *, missing_args_message=None, called_from_command_line=None, **kwargs)
  L63 CommandParser.error(self, message)
  L56 CommandParser.parse_args(self, args=None, namespace=None)
  L70 handle_default_options(options)
  L524 AppCommand.add_arguments(self, parser)
  L565 LabelCommand.add_arguments(self, parser)
  L243 BaseCommand.__init__(self, stdout=None, stderr=None, no_color=False, force_color=False)
  L323 BaseCommand.add_arguments(self, parser)
  L373 BaseCommand.execute(self, *args, **options)
[#3] django/core/management/utils.py
  L112 get_command_line_option(argv, option)
[#4] django/core/management/commands/test.py
  L16 Command.run_from_argv(self, argv)
  L25 Command.add_arguments(self, parser)
[#5] django/utils/autoreload.py
  L214 get_child_arguments()
  L418 WatchmanReloader._watch_root(self, root)
[#6] django/core/management/commands/shell.py
  L34 Command.ipython(self, options)
  L84 Command.handle(self, **options)
  L20 Command.add_arguments(self, parser)
[#7] django/core/management/commands/makemessages.py
  L283 Command.handle(self, *args, **options)
  L216 Command.add_arguments(self, parser)
  L395 Command.gettext_version(self)
  L633 Command.copy_plural_forms(self, msgs, locale)
[#8] django/core/management/commands/runserver.py
  L107 Command.inner_run(self, *args, **options)
  L37 Command.add_arguments(self, parser)
  L55 Command.execute(self, *args, **options)
  L67 Command.handle(self, *args, **options)
[#9] django/core/management/commands/sqlmigrate.py
  L12 Command.add_arguments(self, parser)
  L31 Command.handle(self, *args, **options)
[#10] django/contrib/auth/management/commands/changepassword.py
  L23 Command.add_arguments(self, parser)
[#11] django/core/management/templates.py
  L40 TemplateCommand.add_arguments(self, parser)
  L58 TemplateCommand.handle(self, app_or_project, name, target=None, **options)
  L211 TemplateCommand.validate_name(self, name, name_or_dir='name')
[#12] django/core/management/commands/testserver.py
  L11 Command.add_arguments(self, parser)
[#13] django/core/management/commands/loaddata.py
  L45 Command.add_arguments(self, parser)
[#14] django/contrib/gis/management/commands/ogrinspect.py
  L42 Command.add_arguments(self, parser)
[#15] django/core/management/commands/squashmigrations.py
  L15 Command.add_arguments(self, parser)
  L45 Command.handle(self, **options)
[#16] django/contrib/auth/management/commands/createsuperuser.py
  L34 Command.add_arguments(self, parser)
  L77 Command.execute(self, *args, **options)
[#17] django/contrib/contenttypes/management/commands/remove_stale_contenttypes.py
  L12 Command.add_arguments(self, parser)
[#18] django/core/management/commands/makemigrations.py
  L27 Command.add_arguments(self, parser)
[#19] django/core/management/commands/createcachetable.py
  L15 Command.add_arguments(self, parser)
[#20] django/template/base.py
  L426 Parser.parse(self, parse_until=None)
  L520 Parser.invalid_block_tag(self, token, command, parse_until=None)
  L537 Parser.unclosed_block_tag(self, parse_until)
[#21] django/core/management/commands/flush.py
  L17 Command.add_arguments(self, parser)
  L27 Command.handle(self, **options)
[#22] django/core/management/commands/compilemessages.py
  L38 Command.add_arguments(self, parser)
  L59 Command.handle(self, **options)
  L118 Command.compile_messages(self, locations)
[#23] django/db/backends/base/creation.py
  L30 BaseDatabaseCreation.create_test_db(self, verbosity=1, autoclobber=False, serialize=True, keepdb=False)
  L176 BaseDatabaseCreation._create_test_db(self, verbosity, autoclobber, keepdb=False)
[#24] django/contrib/staticfiles/management/commands/runserver.py
  L11 Command.add_arguments(self, parser)
[#25] django/core/management/commands/migrate.py
  L25 Command.add_arguments(self, parser)
  L72 Command.handle(self, *args, **options)
[#26] django/core/management/commands/sendtestemail.py
  L12 Command.add_arguments(self, parser)
  L26 Command.handle(self, *args, **kwargs)
[#27] django/contrib/staticfiles/management/commands/collectstatic.py
  L38 Command.add_arguments(self, parser)
  L244 Command.delete_file(self, path, prefixed_path, source_storage)
[#28] django/contrib/staticfiles/management/commands/findstatic.py
  L11 Command.add_arguments(self, parser)
[#29] django/core/management/commands/sqlflush.py
  L14 Command.add_arguments(self, parser)
[#30] django/core/management/commands/sqlsequencereset.py
  L10 Command.add_arguments(self, parser)
[#31] django/db/backends/oracle/creation.py
  L30 DatabaseCreation._create_test_db(self, verbosity=1, autoclobber=False, keepdb=False)
  L130 DatabaseCreation._handle_objects_preventing_db_destruction(self, cursor, parameters, verbosity, autoclobber)
[#32] django/core/management/commands/dumpdata.py
  L20 Command.add_arguments(self, parser)
[#33] django/core/management/commands/check.py
  L12 Command.add_arguments(self, parser)
[#34] django/db/models/fields/__init__.py
  L775 Field.contribute_to_class(self, cls, name, private_only=False)
[#35] django/core/management/commands/inspectdb.py
  L15 Command.add_arguments(self, parser)
[#36] django/core/management/commands/diffsettings.py
  L15 Command.add_arguments(self, parser)
[#37] django/core/management/commands/dbshell.py
  L15 Command.add_arguments(self, parser)
  L23 Command.handle(self, **options)
[#38] django/db/migrations/writer.py
  L129 MigrationWriter.as_string(self)
[#39] django/test/runner.py
  L437 DiscoverRunner.__init__(self, pattern=None, top_level=None, verbosity=1, interactive=True, failfast=False, keepdb=False, reverse=False, debug_mode=False, debug_sql=False, parallel=0, tags=None, exclude_tags=None, test_name_patterns=None, pdb=False, buffer=False, enable_faulthandler=True, timing=False, **kwargs)
[#40] django/db/utils.py
  L137 ConnectionHandler.__init__(self, databases=None)
[#41] django/core/management/commands/showmigrations.py
  L12 Command.add_arguments(self, parser)
  L65 Command.show_list(self, connection, app_names=None)
[#42] django/db/backends/base/base.py
  L48 BaseDatabaseWrapper.__init__(self, settings_dict, alias=DEFAULT_DB_ALIAS)
[#43] django/db/backends/mysql/introspection.py
  L73 DatabaseIntrospection.get_table_description(self, cursor, table_name)
[#44] django/db/models/fields/related.py
  L1606 ManyToManyField.contribute_to_class(self, cls, name, **kwargs)
[#45] django/template/loader_tags.py
  L255 do_extends(parser, token)
[#46] django/db/migrations/questioner.py
  L25 MigrationQuestioner.ask_initial(self, app_label)
  L143 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
[#47] django/forms/formsets.py
  L246 BaseFormSet.ordered_forms(self)
[#48] django/db/backends/postgresql/creation.py
  L36 DatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
[#49] django/contrib/sitemaps/management/commands/ping_google.py
  L8 Command.add_arguments(self, parser)
[#50] django/template/defaulttags.py
  L546 cycle(parser, token)
[#51] django/core/management/commands/startproject.py
  L13 Command.handle(self, **options)
[#52] django/db/models/manager.py
  L41 BaseManager.deconstruct(self)
[#53] django/db/models/sql/query.py
  L1942 Query.add_ordering(self, *ordering)
[#54] django/contrib/gis/utils/layermapping.py
  L481 LayerMapping.save(self, verbose=False, fid_range=False, step=False, progress=False, silent=False, stream=sys.stdout, strict=False)
[#55] django/forms/fields.py
  L58 Field.__init__(self, *, required=True, widget=None, label=None, initial=None, help_text='', error_messages=None, show_hidden_initial=False, validators=(), localize=False, disabled=False, label_suffix=None)
```

## Pure 10k model response

```text
REASONING: The issue is related to how the `ManagementUtility` class in Django parses the program name from `sys.argv`. The code snippet provided shows that the `prog_name` attribute is set based on `os.path.basename(self.argv[0])`, which is correct. However, when `CommandParser` is created later, it uses `sys.argv[0]` instead of `self.prog_name`. This discrepancy causes issues when using `execute_from_command_line` with an incorrect `sys.argv[0]`.

FILES:
django/core/management/__init__.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
ManagementUtility instantiates CommandParser without passing already-computed prog argument
Description
	
ManagementUtility ​goes to the trouble to parse the program name from the argv it's passed rather than from sys.argv: 
	def __init__(self, argv=None):
		self.argv = argv or sys.argv[:]
		self.prog_name = os.path.basename(self.argv[0])
		if self.prog_name == '__main__.py':
			self.prog_name = 'python -m django'
But then when it needs to parse --pythonpath and --settings, it ​uses the program name from sys.argv: 
		parser = CommandParser(usage='%(prog)s subcommand [options] [args]', add_help=False, allow_abbrev=False)
Above "%(prog)s" ​refers to sys.argv[0]. Instead, it should refer to self.prog_name. This can fixed as follows:
		parser = CommandParser(
			prog=self.prog_name,
			usage='%(prog)s subcommand [options] [args]',
			add_help=False,
			allow_abbrev=False)
I'm aware that execute_from_command_line is a private API, but it'd be really convenient for me if it worked properly in my weird embedded environment where sys.argv[0] is ​incorrectly None. If passing my own argv to execute_from_command_line avoided all the ensuing exceptions, I wouldn't have to modify sys.argv[0] globally as I'm doing in the meantime.

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
django/core/management/__init__.py
  L188 ManagementUtility.__init__(self, argv=None)
  L334 ManagementUtility.execute(self)
  L411 execute_from_command_line(argv=None)
  L228 ManagementUtility.fetch_command(self, subcommand)
  L195 ManagementUtility.main_help_text(self, commands_only=False)
  L260 ManagementUtility.autocomplete(self)
  L78 call_command(command_name, *args, **options)
django/core/management/base.py
  L329 BaseCommand.print_help(self, prog_name, subcommand)
  L275 BaseCommand.create_parser(self, prog_name, subcommand, **kwargs)
  L337 BaseCommand.run_from_argv(self, argv)
  L51 CommandParser.__init__(self, *, missing_args_message=None, called_from_command_line=None, **kwargs)
  L63 CommandParser.error(self, message)
  L56 CommandParser.parse_args(self, args=None, namespace=None)
  L70 handle_default_options(options)
  L524 AppCommand.add_arguments(self, parser)
  L565 LabelCommand.add_arguments(self, parser)
  L243 BaseCommand.__init__(self, stdout=None, stderr=None, no_color=False, force_color=False)
  L323 BaseCommand.add_arguments(self, parser)
  L373 BaseCommand.execute(self, *args, **options)
django/core/management/utils.py
  L112 get_command_line_option(argv, option)
django/core/management/commands/test.py
  L16 Command.run_from_argv(self, argv)
  L25 Command.add_arguments(self, parser)
django/utils/autoreload.py
  L214 get_child_arguments()
  L418 WatchmanReloader._watch_root(self, root)
django/core/management/commands/shell.py
  L34 Command.ipython(self, options)
  L84 Command.handle(self, **options)
  L20 Command.add_arguments(self, parser)
django/core/management/commands/makemessages.py
  L283 Command.handle(self, *args, **options)
  L216 Command.add_arguments(self, parser)
  L395 Command.gettext_version(self)
  L633 Command.copy_plural_forms(self, msgs, locale)
django/core/management/commands/runserver.py
  L107 Command.inner_run(self, *args, **options)
  L37 Command.add_arguments(self, parser)
  L55 Command.execute(self, *args, **options)
  L67 Command.handle(self, *args, **options)
django/core/management/commands/sqlmigrate.py
  L12 Command.add_arguments(self, parser)
  L31 Command.handle(self, *args, **options)
django/contrib/auth/management/commands/changepassword.py
  L23 Command.add_arguments(self, parser)
django/core/management/templates.py
  L40 TemplateCommand.add_arguments(self, parser)
  L58 TemplateCommand.handle(self, app_or_project, name, target=None, **options)
  L211 TemplateCommand.validate_name(self, name, name_or_dir='name')
django/core/management/commands/testserver.py
  L11 Command.add_arguments(self, parser)
django/core/management/commands/loaddata.py
  L45 Command.add_arguments(self, parser)
django/contrib/gis/management/commands/ogrinspect.py
  L42 Command.add_arguments(self, parser)
django/core/management/commands/squashmigrations.py
  L15 Command.add_arguments(self, parser)
  L45 Command.handle(self, **options)
django/contrib/auth/management/commands/createsuperuser.py
  L34 Command.add_arguments(self, parser)
  L77 Command.execute(self, *args, **options)
django/contrib/contenttypes/management/commands/remove_stale_contenttypes.py
  L12 Command.add_arguments(self, parser)
django/core/management/commands/makemigrations.py
  L27 Command.add_arguments(self, parser)
django/core/management/commands/createcachetable.py
  L15 Command.add_arguments(self, parser)
django/template/base.py
  L426 Parser.parse(self, parse_until=None)
  L520 Parser.invalid_block_tag(self, token, command, parse_until=None)
  L537 Parser.unclosed_block_tag(self, parse_until)
django/core/management/commands/flush.py
  L17 Command.add_arguments(self, parser)
  L27 Command.handle(self, **options)
django/core/management/commands/compilemessages.py
  L38 Command.add_arguments(self, parser)
  L59 Command.handle(self, **options)
  L118 Command.compile_messages(self, locations)
django/db/backends/base/creation.py
  L30 BaseDatabaseCreation.create_test_db(self, verbosity=1, autoclobber=False, serialize=True, keepdb=False)
  L176 BaseDatabaseCreation._create_test_db(self, verbosity, autoclobber, keepdb=False)
django/contrib/staticfiles/management/commands/runserver.py
  L11 Command.add_arguments(self, parser)
django/core/management/commands/migrate.py
  L25 Command.add_arguments(self, parser)
  L72 Command.handle(self, *args, **options)
django/core/management/commands/sendtestemail.py
  L12 Command.add_arguments(self, parser)
  L26 Command.handle(self, *args, **kwargs)
django/contrib/staticfiles/management/commands/collectstatic.py
  L38 Command.add_arguments(self, parser)
  L244 Command.delete_file(self, path, prefixed_path, source_storage)
django/contrib/staticfiles/management/commands/findstatic.py
  L11 Command.add_arguments(self, parser)
django/core/management/commands/sqlflush.py
  L14 Command.add_arguments(self, parser)
django/core/management/commands/sqlsequencereset.py
  L10 Command.add_arguments(self, parser)
django/db/backends/oracle/creation.py
  L30 DatabaseCreation._create_test_db(self, verbosity=1, autoclobber=False, keepdb=False)
  L130 DatabaseCreation._handle_objects_preventing_db_destruction(self, cursor, parameters, verbosity, autoclobber)
django/core/management/commands/dumpdata.py
  L20 Command.add_arguments(self, parser)
django/core/management/commands/check.py
  L12 Command.add_arguments(self, parser)
django/db/models/fields/__init__.py
  L775 Field.contribute_to_class(self, cls, name, private_only=False)
django/core/management/commands/inspectdb.py
  L15 Command.add_arguments(self, parser)
django/core/management/commands/diffsettings.py
  L15 Command.add_arguments(self, parser)
django/core/management/commands/dbshell.py
  L15 Command.add_arguments(self, parser)
  L23 Command.handle(self, **options)
django/db/migrations/writer.py
  L129 MigrationWriter.as_string(self)
django/test/runner.py
  L437 DiscoverRunner.__init__(self, pattern=None, top_level=None, verbosity=1, interactive=True, failfast=False, keepdb=False, reverse=False, debug_mode=False, debug_sql=False, parallel=0, tags=None, exclude_tags=None, test_name_patterns=None, pdb=False, buffer=False, enable_faulthandler=True, timing=False, **kwargs)
django/db/utils.py
  L137 ConnectionHandler.__init__(self, databases=None)
django/core/management/commands/showmigrations.py
  L12 Command.add_arguments(self, parser)
  L65 Command.show_list(self, connection, app_names=None)
django/db/backends/base/base.py
  L48 BaseDatabaseWrapper.__init__(self, settings_dict, alias=DEFAULT_DB_ALIAS)
django/db/backends/mysql/introspection.py
  L73 DatabaseIntrospection.get_table_description(self, cursor, table_name)
django/db/models/fields/related.py
  L1606 ManyToManyField.contribute_to_class(self, cls, name, **kwargs)
django/template/loader_tags.py
  L255 do_extends(parser, token)
django/db/migrations/questioner.py
  L25 MigrationQuestioner.ask_initial(self, app_label)
  L143 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
django/forms/formsets.py
  L246 BaseFormSet.ordered_forms(self)
django/db/backends/postgresql/creation.py
  L36 DatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
django/contrib/sitemaps/management/commands/ping_google.py
  L8 Command.add_arguments(self, parser)
django/template/defaulttags.py
  L546 cycle(parser, token)
django/core/management/commands/startproject.py
  L13 Command.handle(self, **options)
django/db/models/manager.py
  L41 BaseManager.deconstruct(self)
django/db/models/sql/query.py
  L1942 Query.add_ordering(self, *ordering)
django/contrib/gis/utils/layermapping.py
  L481 LayerMapping.save(self, verbose=False, fid_range=False, step=False, progress=False, silent=False, stream=sys.stdout, strict=False)
django/forms/fields.py
  L58 Field.__init__(self, *, required=True, widget=None, label=None, initial=None, help_text='', error_messages=None, show_hidden_initial=False, validators=(), localize=False, disabled=False, label_suffix=None)
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
