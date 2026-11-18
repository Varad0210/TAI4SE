# django__django-13658 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `django/core/management/__init__.py` |
| Gold in BM25 view | ✅ #1 of 60 files |
| View tokens | 3196 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `django/core/management/__init__.py` |
| SWE-agent `none` | ❌ | context_overflow | 26 | — |
| SWE-agent `mask` | ❌ | step_limit | 29 | — |
| SWE-agent `custom` | ❌ | step_limit | 29 | — |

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

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/core/management/__init__.py  ◀ GOLD
  L188 ManagementUtility.__init__(self, argv=None)  ◀ GOLD
  L334 ManagementUtility.execute(self)  ◀ GOLD
    calls: BaseCommand.print_help, BaseCommand.create_parser, BaseCommand.run_from_argv  ◀ GOLD
  L411 execute_from_command_line(argv=None)  ◀ GOLD
  L228 ManagementUtility.fetch_command(self, subcommand)  ◀ GOLD
    calls: WKTWriter.write  ◀ GOLD
    called by: ManagementUtility.execute, ManagementUtility.autocomplete  ◀ GOLD
  L195 ManagementUtility.main_help_text(self, commands_only=False)  ◀ GOLD
    called by: ManagementUtility.execute  ◀ GOLD
  L260 ManagementUtility.autocomplete(self)  ◀ GOLD
    calls: BaseCommand.create_parser, ManagementUtility.fetch_command  ◀ GOLD
    called by: ManagementUtility.execute  ◀ GOLD
  L78 call_command(command_name, *args, **options)  ◀ GOLD
    calls: BaseCommand.create_parser, CommandParser.parse_args  ◀ GOLD
    called by: BaseDatabaseCreation.create_test_db  ◀ GOLD
[#2] django/core/management/base.py
  L329 BaseCommand.print_help(self, prog_name, subcommand)
    calls: BaseCommand.create_parser
    called by: ManagementUtility.execute
  L275 BaseCommand.create_parser(self, prog_name, subcommand, **kwargs)
    called by: ManagementUtility.execute, BaseCommand.print_help, BaseCommand.run_from_argv
  L337 BaseCommand.run_from_argv(self, argv)
    calls: BaseCommand.create_parser
    called by: ManagementUtility.execute, Command.run_from_argv
  L51 CommandParser.__init__(self, *, missing_args_message=None, called_from_command_line=None, **kwargs)
  L63 CommandParser.error(self, message)
    called by: CommandParser.parse_args
  L56 CommandParser.parse_args(self, args=None, namespace=None)
    calls: CommandParser.error
    called by: BaseCommand.run_from_argv, call_command
  L70 handle_default_options(options)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv
  L524 AppCommand.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L565 LabelCommand.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L243 BaseCommand.__init__(self, stdout=None, stderr=None, no_color=False, force_color=False)
  L323 BaseCommand.add_arguments(self, parser)
    called by: BaseCommand.create_parser
  L373 BaseCommand.execute(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write
    called by: BaseCommand.run_from_argv
  [bridge] L150 OutputWrapper.write(self, msg='', style_func=None, ending=None)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
[#3] django/core/management/utils.py
  L112 get_command_line_option(argv, option)
    called by: Command.run_from_argv
[#4] django/core/management/commands/test.py
  L16 Command.run_from_argv(self, argv)
    calls: get_command_line_option, BaseCommand.run_from_argv
    called by: ManagementUtility.execute
  L25 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#5] django/utils/autoreload.py
  L214 get_child_arguments()
  L418 WatchmanReloader._watch_root(self, root)
[#6] django/core/management/commands/shell.py
  L34 Command.ipython(self, options)
  L84 Command.handle(self, **options)
  L20 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#7] django/core/management/commands/makemessages.py
  L283 Command.handle(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
  L216 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L395 Command.gettext_version(self)
  L633 Command.copy_plural_forms(self, msgs, locale)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
[#8] django/core/management/commands/runserver.py
  L107 Command.inner_run(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
  L37 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L55 Command.execute(self, *args, **options)
    overrides: BaseCommand.execute
  L67 Command.handle(self, *args, **options)
[#9] django/core/management/commands/sqlmigrate.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L31 Command.handle(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
[#10] django/contrib/auth/management/commands/changepassword.py
  L23 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#11] django/core/management/templates.py
  L40 TemplateCommand.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L58 TemplateCommand.handle(self, app_or_project, name, target=None, **options)
    calls: TemplateCommand.validate_name, WKTWriter.write, WKBWriter.write
  L211 TemplateCommand.validate_name(self, name, name_or_dir='name')
    called by: TemplateCommand.handle
[#12] django/core/management/commands/testserver.py
  L11 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#13] django/core/management/commands/loaddata.py
  L45 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#14] django/contrib/gis/management/commands/ogrinspect.py
  L42 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#15] django/core/management/commands/squashmigrations.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L45 Command.handle(self, **options)
    calls: MigrationWriter.as_string, WKTWriter.write, WKBWriter.write
[#16] django/contrib/auth/management/commands/createsuperuser.py
  L34 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L77 Command.execute(self, *args, **options)
    overrides: BaseCommand.execute
[#17] django/contrib/contenttypes/management/commands/remove_stale_contenttypes.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#18] django/core/management/commands/makemigrations.py
  L27 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#19] django/core/management/commands/createcachetable.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#20] django/template/base.py
  L426 Parser.parse(self, parse_until=None)
    calls: Parser.invalid_block_tag, Parser.unclosed_block_tag
    called by: do_extends
  L520 Parser.invalid_block_tag(self, token, command, parse_until=None)
    called by: Parser.parse
  L537 Parser.unclosed_block_tag(self, parse_until)
    called by: Parser.parse
[#21] django/core/management/commands/flush.py
  L17 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L27 Command.handle(self, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
[#22] django/core/management/commands/compilemessages.py
  L38 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L59 Command.handle(self, **options)
    calls: Command.compile_messages
  L118 Command.compile_messages(self, locations)
    calls: WKTWriter.write, WKBWriter.write
    called by: Command.handle [django/core/management/commands/compilemessages.py]
[#23] django/db/backends/base/creation.py
  L30 BaseDatabaseCreation.create_test_db(self, verbosity=1, autoclobber=False, serialize=True, keepdb=False)
    calls: call_command, BaseDatabaseCreation._create_test_db
  L176 BaseDatabaseCreation._create_test_db(self, verbosity, autoclobber, keepdb=False)
    called by: BaseDatabaseCreation.create_test_db
[#24] django/contrib/staticfiles/management/commands/runserver.py
  L11 Command.add_arguments(self, parser)
[#25] django/core/management/commands/migrate.py
  L25 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L72 Command.handle(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
[#26] django/core/management/commands/sendtestemail.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L26 Command.handle(self, *args, **kwargs)
[#27] django/contrib/staticfiles/management/commands/collectstatic.py
  L38 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L244 Command.delete_file(self, path, prefixed_path, source_storage)
[#28] django/contrib/staticfiles/management/commands/findstatic.py
  L11 Command.add_arguments(self, parser)
    overrides: LabelCommand.add_arguments
[#29] django/core/management/commands/sqlflush.py
  L14 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#30] django/core/management/commands/sqlsequencereset.py
  L10 Command.add_arguments(self, parser)
    overrides: AppCommand.add_arguments
[#31] django/db/backends/oracle/creation.py
  L30 DatabaseCreation._create_test_db(self, verbosity=1, autoclobber=False, keepdb=False)
    calls: DatabaseCreation._handle_objects_preventing_db_destruction
    overrides: BaseDatabaseCreation._create_test_db
  L130 DatabaseCreation._handle_objects_preventing_db_destruction(self, cursor, parameters, verbosity, autoclobber)
    called by: DatabaseCreation._create_test_db
[#32] django/core/management/commands/dumpdata.py
  L20 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#33] django/core/management/commands/check.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#34] django/db/models/fields/__init__.py
  L775 Field.contribute_to_class(self, cls, name, private_only=False)
[#35] django/core/management/commands/inspectdb.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#36] django/core/management/commands/diffsettings.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#37] django/core/management/commands/dbshell.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L23 Command.handle(self, **options)
[#38] django/db/migrations/writer.py
  L129 MigrationWriter.as_string(self)
    called by: Command.handle [django/core/management/commands/squashmigrations.py]
[#39] django/test/runner.py
  L437 DiscoverRunner.__init__(self, pattern=None, top_level=None, verbosity=1, interactive=True, failfast=False, keepdb=False, reverse=False, debug_mode=False, debug_sql=False, parallel=0, tags=None, exclude_tags=None, test_name_patterns=None, pdb=False, buffer=False, enable_faulthandler=True, timing=False, **kwargs)
[#40] django/db/utils.py
  L137 ConnectionHandler.__init__(self, databases=None)
[#41] django/core/management/commands/showmigrations.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L65 Command.show_list(self, connection, app_names=None)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
[#42] django/db/backends/base/base.py
  L48 BaseDatabaseWrapper.__init__(self, settings_dict, alias=DEFAULT_DB_ALIAS)
[#43] django/db/backends/mysql/introspection.py
  L73 DatabaseIntrospection.get_table_description(self, cursor, table_name)
[#44] django/db/models/fields/related.py
  L1606 ManyToManyField.contribute_to_class(self, cls, name, **kwargs)
[#45] django/template/loader_tags.py
  L255 do_extends(parser, token)
    calls: Parser.parse
[#46] django/db/migrations/questioner.py
  L25 MigrationQuestioner.ask_initial(self, app_label)
  L143 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
[#47] django/forms/formsets.py
  L246 BaseFormSet.ordered_forms(self)
[#48] django/db/backends/postgresql/creation.py
  L36 DatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
[#49] django/contrib/sitemaps/management/commands/ping_google.py
  L8 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
[#50] django/template/defaulttags.py
  L546 cycle(parser, token)
[#51] django/core/management/commands/startproject.py
  L13 Command.handle(self, **options)
    overrides: TemplateCommand.handle
[#52] django/db/models/manager.py
  L41 BaseManager.deconstruct(self)
[#53] django/db/models/sql/query.py
  L1942 Query.add_ordering(self, *ordering)
[#54] django/contrib/gis/utils/layermapping.py
  L481 LayerMapping.save(self, verbose=False, fid_range=False, step=False, progress=False, silent=False, stream=sys.stdout, strict=False)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
[#55] django/forms/fields.py
  L58 Field.__init__(self, *, required=True, widget=None, label=None, initial=None, help_text='', error_messages=None, show_hidden_initial=False, validators=(), localize=False, disabled=False, label_suffix=None)
[#56] django/contrib/gis/geos/prototypes/io.py
  [bridge] L175 WKTWriter.write(self, geom)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
  [bridge] L234 WKBWriter.write(self, geom)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
[#57] django/core/files/base.py
  [bridge] L143 ContentFile.write(self, data)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
[#58] django/http/response.py
  [bridge] L295 HttpResponseBase.write(self, content)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
  [bridge] L369 HttpResponse.write(self, content)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
[#59] django/test/client.py
  [bridge] L82 FakePayload.write(self, content)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
[#60] django/utils/feedgenerator.py
  [bridge] L145 SyndicationFeed.write(self, outfile, encoding)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
  [bridge] L190 RssFeed.write(self, outfile, encoding)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
  [bridge] L299 Atom1Feed.write(self, outfile, encoding)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
```

## Pure 10k model response

```text
REASONING: The issue is related to how the `ManagementUtility` class handles the program name (`self.prog_name`) when parsing command-line arguments. Specifically, the `CommandParser` instances created within `ManagementUtility` are using `sys.argv[0]` instead of `self.prog_name`, which leads to incorrect behavior when dealing with certain command-line options like `--pythonpath` and `--settings`.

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
    calls: BaseCommand.print_help, BaseCommand.create_parser, BaseCommand.run_from_argv
  L411 execute_from_command_line(argv=None)
  L228 ManagementUtility.fetch_command(self, subcommand)
    calls: WKTWriter.write
    called by: ManagementUtility.execute, ManagementUtility.autocomplete
  L195 ManagementUtility.main_help_text(self, commands_only=False)
    called by: ManagementUtility.execute
  L260 ManagementUtility.autocomplete(self)
    calls: BaseCommand.create_parser, ManagementUtility.fetch_command
    called by: ManagementUtility.execute
  L78 call_command(command_name, *args, **options)
    calls: BaseCommand.create_parser, CommandParser.parse_args
    called by: BaseDatabaseCreation.create_test_db
django/core/management/base.py
  L329 BaseCommand.print_help(self, prog_name, subcommand)
    calls: BaseCommand.create_parser
    called by: ManagementUtility.execute
  L275 BaseCommand.create_parser(self, prog_name, subcommand, **kwargs)
    called by: ManagementUtility.execute, BaseCommand.print_help, BaseCommand.run_from_argv
  L337 BaseCommand.run_from_argv(self, argv)
    calls: BaseCommand.create_parser
    called by: ManagementUtility.execute, Command.run_from_argv
  L51 CommandParser.__init__(self, *, missing_args_message=None, called_from_command_line=None, **kwargs)
  L63 CommandParser.error(self, message)
    called by: CommandParser.parse_args
  L56 CommandParser.parse_args(self, args=None, namespace=None)
    calls: CommandParser.error
    called by: BaseCommand.run_from_argv, call_command
  L70 handle_default_options(options)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv
  L524 AppCommand.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L565 LabelCommand.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L243 BaseCommand.__init__(self, stdout=None, stderr=None, no_color=False, force_color=False)
  L323 BaseCommand.add_arguments(self, parser)
    called by: BaseCommand.create_parser
  L373 BaseCommand.execute(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write
    called by: BaseCommand.run_from_argv
  [bridge] L150 OutputWrapper.write(self, msg='', style_func=None, ending=None)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
django/core/management/utils.py
  L112 get_command_line_option(argv, option)
    called by: Command.run_from_argv
django/core/management/commands/test.py
  L16 Command.run_from_argv(self, argv)
    calls: get_command_line_option, BaseCommand.run_from_argv
    called by: ManagementUtility.execute
  L25 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/utils/autoreload.py
  L214 get_child_arguments()
  L418 WatchmanReloader._watch_root(self, root)
django/core/management/commands/shell.py
  L34 Command.ipython(self, options)
  L84 Command.handle(self, **options)
  L20 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/makemessages.py
  L283 Command.handle(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
  L216 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L395 Command.gettext_version(self)
  L633 Command.copy_plural_forms(self, msgs, locale)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
django/core/management/commands/runserver.py
  L107 Command.inner_run(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
  L37 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L55 Command.execute(self, *args, **options)
    overrides: BaseCommand.execute
  L67 Command.handle(self, *args, **options)
django/core/management/commands/sqlmigrate.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L31 Command.handle(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
django/contrib/auth/management/commands/changepassword.py
  L23 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/templates.py
  L40 TemplateCommand.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L58 TemplateCommand.handle(self, app_or_project, name, target=None, **options)
    calls: TemplateCommand.validate_name, WKTWriter.write, WKBWriter.write
  L211 TemplateCommand.validate_name(self, name, name_or_dir='name')
    called by: TemplateCommand.handle
django/core/management/commands/testserver.py
  L11 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/loaddata.py
  L45 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/contrib/gis/management/commands/ogrinspect.py
  L42 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/squashmigrations.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L45 Command.handle(self, **options)
    calls: MigrationWriter.as_string, WKTWriter.write, WKBWriter.write
django/contrib/auth/management/commands/createsuperuser.py
  L34 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L77 Command.execute(self, *args, **options)
    overrides: BaseCommand.execute
django/contrib/contenttypes/management/commands/remove_stale_contenttypes.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/makemigrations.py
  L27 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/createcachetable.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/template/base.py
  L426 Parser.parse(self, parse_until=None)
    calls: Parser.invalid_block_tag, Parser.unclosed_block_tag
    called by: do_extends
  L520 Parser.invalid_block_tag(self, token, command, parse_until=None)
    called by: Parser.parse
  L537 Parser.unclosed_block_tag(self, parse_until)
    called by: Parser.parse
django/core/management/commands/flush.py
  L17 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L27 Command.handle(self, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
django/core/management/commands/compilemessages.py
  L38 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L59 Command.handle(self, **options)
    calls: Command.compile_messages
  L118 Command.compile_messages(self, locations)
    calls: WKTWriter.write, WKBWriter.write
    called by: Command.handle [django/core/management/commands/compilemessages.py]
django/db/backends/base/creation.py
  L30 BaseDatabaseCreation.create_test_db(self, verbosity=1, autoclobber=False, serialize=True, keepdb=False)
    calls: call_command, BaseDatabaseCreation._create_test_db
  L176 BaseDatabaseCreation._create_test_db(self, verbosity, autoclobber, keepdb=False)
    called by: BaseDatabaseCreation.create_test_db
django/contrib/staticfiles/management/commands/runserver.py
  L11 Command.add_arguments(self, parser)
django/core/management/commands/migrate.py
  L25 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L72 Command.handle(self, *args, **options)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
django/core/management/commands/sendtestemail.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L26 Command.handle(self, *args, **kwargs)
django/contrib/staticfiles/management/commands/collectstatic.py
  L38 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L244 Command.delete_file(self, path, prefixed_path, source_storage)
django/contrib/staticfiles/management/commands/findstatic.py
  L11 Command.add_arguments(self, parser)
    overrides: LabelCommand.add_arguments
django/core/management/commands/sqlflush.py
  L14 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/sqlsequencereset.py
  L10 Command.add_arguments(self, parser)
    overrides: AppCommand.add_arguments
django/db/backends/oracle/creation.py
  L30 DatabaseCreation._create_test_db(self, verbosity=1, autoclobber=False, keepdb=False)
    calls: DatabaseCreation._handle_objects_preventing_db_destruction
    overrides: BaseDatabaseCreation._create_test_db
  L130 DatabaseCreation._handle_objects_preventing_db_destruction(self, cursor, parameters, verbosity, autoclobber)
    called by: DatabaseCreation._create_test_db
django/core/management/commands/dumpdata.py
  L20 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/check.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/db/models/fields/__init__.py
  L775 Field.contribute_to_class(self, cls, name, private_only=False)
django/core/management/commands/inspectdb.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/diffsettings.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/core/management/commands/dbshell.py
  L15 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L23 Command.handle(self, **options)
django/db/migrations/writer.py
  L129 MigrationWriter.as_string(self)
    called by: Command.handle [django/core/management/commands/squashmigrations.py]
django/test/runner.py
  L437 DiscoverRunner.__init__(self, pattern=None, top_level=None, verbosity=1, interactive=True, failfast=False, keepdb=False, reverse=False, debug_mode=False, debug_sql=False, parallel=0, tags=None, exclude_tags=None, test_name_patterns=None, pdb=False, buffer=False, enable_faulthandler=True, timing=False, **kwargs)
django/db/utils.py
  L137 ConnectionHandler.__init__(self, databases=None)
django/core/management/commands/showmigrations.py
  L12 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
  L65 Command.show_list(self, connection, app_names=None)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
django/db/backends/base/base.py
  L48 BaseDatabaseWrapper.__init__(self, settings_dict, alias=DEFAULT_DB_ALIAS)
django/db/backends/mysql/introspection.py
  L73 DatabaseIntrospection.get_table_description(self, cursor, table_name)
django/db/models/fields/related.py
  L1606 ManyToManyField.contribute_to_class(self, cls, name, **kwargs)
django/template/loader_tags.py
  L255 do_extends(parser, token)
    calls: Parser.parse
django/db/migrations/questioner.py
  L25 MigrationQuestioner.ask_initial(self, app_label)
  L143 InteractiveMigrationQuestioner.ask_not_null_addition(self, field_name, model_name)
django/forms/formsets.py
  L246 BaseFormSet.ordered_forms(self)
django/db/backends/postgresql/creation.py
  L36 DatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
django/contrib/sitemaps/management/commands/ping_google.py
  L8 Command.add_arguments(self, parser)
    overrides: BaseCommand.add_arguments
django/template/defaulttags.py
  L546 cycle(parser, token)
django/core/management/commands/startproject.py
  L13 Command.handle(self, **options)
    overrides: TemplateCommand.handle
django/db/models/manager.py
  L41 BaseManager.deconstruct(self)
django/db/models/sql/query.py
  L1942 Query.add_ordering(self, *ordering)
django/contrib/gis/utils/layermapping.py
  L481 LayerMapping.save(self, verbose=False, fid_range=False, step=False, progress=False, silent=False, stream=sys.stdout, strict=False)
    calls: WKTWriter.write, WKBWriter.write, ContentFile.write
django/forms/fields.py
  L58 Field.__init__(self, *, required=True, widget=None, label=None, initial=None, help_text='', error_messages=None, show_hidden_initial=False, validators=(), localize=False, disabled=False, label_suffix=None)
django/contrib/gis/geos/prototypes/io.py
  [bridge] L175 WKTWriter.write(self, geom)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
  [bridge] L234 WKBWriter.write(self, geom)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
django/core/files/base.py
  [bridge] L143 ContentFile.write(self, data)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
django/http/response.py
  [bridge] L295 HttpResponseBase.write(self, content)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
  [bridge] L369 HttpResponse.write(self, content)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
django/test/client.py
  [bridge] L82 FakePayload.write(self, content)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
django/utils/feedgenerator.py
  [bridge] L145 SyndicationFeed.write(self, outfile, encoding)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
  [bridge] L190 RssFeed.write(self, outfile, encoding)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
  [bridge] L299 Atom1Feed.write(self, outfile, encoding)
    called by: ManagementUtility.execute, BaseCommand.run_from_argv, ManagementUtility.fetch_command
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
