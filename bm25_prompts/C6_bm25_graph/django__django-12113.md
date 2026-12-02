# django__django-12113 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `django/db/backends/sqlite3/creation.py` |
| Gold in BM25 view | ✅ #4 of 41 files |
| View tokens | 3720 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `django/db/backends/sqlite3/base.py`, `django/db/backends/sqlite3/creation.py`, `django/db/backends/sqlite3/introspection.py` (+5) |
| SWE-agent `none` | ❌ | submitted | 7 | `django/db/backends/sqlite3/base.py` |
| SWE-agent `mask` | ❌ | submitted | 9 | `django/db/backends/sqlite3/base.py` |
| SWE-agent `custom` | ❌ | submitted | 7 | `django/db/backends/sqlite3/base.py` |

## Issue

```text
admin_views.test_multidb fails with persistent test SQLite database.
Description
	 
		(last modified by Mariusz Felisiak)
	 
I've tried using persistent SQLite databases for the tests (to make use of
--keepdb), but at least some test fails with:
sqlite3.OperationalError: database is locked
This is not an issue when only using TEST["NAME"] with "default" (which is good enough in terms of performance).
diff --git i/tests/test_sqlite.py w/tests/test_sqlite.py
index f1b65f7d01..9ce4e32e14 100644
--- i/tests/test_sqlite.py
+++ w/tests/test_sqlite.py
@@ -15,9 +15,15 @@
 DATABASES = {
	 'default': {
		 'ENGINE': 'django.db.backends.sqlite3',
+		'TEST': {
+			'NAME': 'test_default.sqlite3'
+		},
	 },
	 'other': {
		 'ENGINE': 'django.db.backends.sqlite3',
+		'TEST': {
+			'NAME': 'test_other.sqlite3'
+		},
	 }
 }
% tests/runtests.py admin_views.test_multidb -v 3 --keepdb --parallel 1
…
Operations to perform:
 Synchronize unmigrated apps: admin_views, auth, contenttypes, messages, sessions, staticfiles
 Apply all migrations: admin, sites
Running pre-migrate handlers for application contenttypes
Running pre-migrate handlers for application auth
Running pre-migrate handlers for application sites
Running pre-migrate handlers for application sessions
Running pre-migrate handlers for application admin
Running pre-migrate handlers for application admin_views
Synchronizing apps without migrations:
 Creating tables...
	Running deferred SQL...
Running migrations:
 No migrations to apply.
Running post-migrate handlers for application contenttypes
Running post-migrate handlers for application auth
Running post-migrate handlers for application sites
Running post-migrate handlers for application sessions
Running post-migrate handlers for application admin
Running post-migrate handlers for application admin_views
System check identified no issues (0 silenced).
ERROR
======================================================================
ERROR: setUpClass (admin_views.test_multidb.MultiDatabaseTests)
----------------------------------------------------------------------
Traceback (most recent call last):
 File "…/Vcs/django/django/db/backends/utils.py", line 84, in _execute
	return self.cursor.execute(sql, params)
 File "…/Vcs/django/django/db/backends/sqlite3/base.py", line 391, in execute
	return Database.Cursor.execute(self, query, params)
sqlite3.OperationalError: database is locked
The above exception was the direct cause of the following exception:
Traceback (most recent call last):
 File "…/Vcs/django/django/test/testcases.py", line 1137, in setUpClass
	cls.setUpTestData()
 File "…/Vcs/django/tests/admin_views/test_multidb.py", line 40, in setUpTestData
	username='admin', password='something', email='test@test.org',
 File "…/Vcs/django/django/contrib/auth/models.py", line 158, in create_superuser
	return self._create_user(username, email, password, **extra_fields)
 File "…/Vcs/django/django/contrib/auth/models.py", line 141, in _create_user
	user.save(using=self._db)
 File "…/Vcs/django/django/contrib/auth/base_user.py", line 66, in save
	super().save(*args, **kwargs)
 File "…/Vcs/django/django/db/models/base.py", line 741, in save
	force_update=force_update, update_fields=update_fields)
 File "…/Vcs/django/django/db/models/base.py", line 779, in save_base
	force_update, using, update_fields,
 File "…/Vcs/django/django/db/models/base.py", line 870, in _save_table
	result = self._do_insert(cls._base_manager, using, fields, update_pk, raw)
 File "…/Vcs/django/django/db/models/base.py", line 908, in _do_insert
	using=using, raw=raw)
 File "…/Vcs/django/django/db/models/manager.py", line 82, in manager_method
	return getattr(self.get_queryset(), name)(*args, **kwargs)
 File "…/Vcs/django/django/db/models/query.py", line 1175, in _insert
	return query.get_compiler(using=using).execute_sql(return_id)
 File "…/Vcs/django/django/db/models/sql/compiler.py", line 1321, in execute_sql
	cursor.execute(sql, params)
 File "…/Vcs/django/django/db/backends/utils.py", line 67, in execute
	return self._execute_with_wrappers(sql, params, many=False, executor=self._execute)
 File "…/Vcs/django/django/db/backends/utils.py", line 76, in _execute_with_wrappers
	return executor(sql, params, many, context)
 File "…/Vcs/django/django/db/backends/utils.py", line 84, in _execute
	return self.cursor.execute(sql, params)
 File "…/Vcs/django/django/db/utils.py", line 89, in __exit__
	raise dj_exc_value.with_traceback(traceback) from exc_value
 File "…/Vcs/django/django/db/backends/utils.py", line 84, in _execute
	return self.cursor.execute(sql, params)
 File "…/Vcs/django/django/db/backends/sqlite3/base.py", line 391, in execute
	return Database.Cursor.execute(self, query, params)
django.db.utils.OperationalError: database is locked

```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/db/backends/sqlite3/base.py
  L397 SQLiteCursorWrapper.execute(self, query, params=None)
    calls: SQLiteCursorWrapper.convert_query
  L375 DatabaseWrapper._start_transaction_under_autocommit(self)
    calls: BaseDatabaseWrapper.cursor
  L298 DatabaseWrapper.enable_constraint_checking(self)
    calls: BaseDatabaseWrapper.cursor
  L257 DatabaseWrapper.create_cursor(self, name=None)
    calls: BaseDatabaseWrapper.cursor
  L289 DatabaseWrapper.disable_constraint_checking(self)
    calls: BaseDatabaseWrapper.cursor
  L403 SQLiteCursorWrapper.executemany(self, query, param_list)
    calls: SQLiteCursorWrapper.convert_query, CursorWrapper.executemany
  L407 SQLiteCursorWrapper.convert_query(self, query)
    called by: SQLiteCursorWrapper.execute, SQLiteCursorWrapper.executemany
  L372 DatabaseWrapper.is_usable(self)
  L384 DatabaseWrapper.is_in_memory_db(self)
  L277 DatabaseWrapper._set_autocommit(self, autocommit)
  L64 check_sqlite_version()
[#2] django/db/backends/utils.py
  L67 CursorWrapper.execute(self, sql, params=None)
    calls: CursorWrapper._execute_with_wrappers
  L73 CursorWrapper._execute_with_wrappers(self, sql, params, many, executor)
    called by: CursorWrapper.execute [django/db/backends/utils.py], CursorWrapper.executemany
  L79 CursorWrapper._execute(self, sql, params, *ignored_wrapper_args)
  L98 CursorDebugWrapper.execute(self, sql, params=None)
    overrides: CursorWrapper.execute [django/db/backends/utils.py], CursorWrapper.execute [django/db/backends/mysql/base.py]
  L70 CursorWrapper.executemany(self, sql, param_list)
    calls: CursorWrapper._execute_with_wrappers
    called by: SQLiteCursorWrapper.executemany
[#3] django/db/backends/sqlite3/operations.py
  L118 DatabaseOperations._quote_params_for_last_executed_query(self, params)
    calls: BaseDatabaseWrapper.cursor
    called by: DatabaseOperations.last_executed_query
  L171 DatabaseOperations.__references_graph(self, table_name)
    calls: BaseDatabaseWrapper.cursor
  L145 DatabaseOperations.last_executed_query(self, cursor, sql, params)
    calls: DatabaseOperations._quote_params_for_last_executed_query
  L191 DatabaseOperations._references_graph(self)
  L77 DatabaseOperations.format_for_duration_arithmetic(self, sql)
  L301 DatabaseOperations.bulk_insert_sql(self, fields, placeholder_rows)
  L115 DatabaseOperations.pk_default_value(self)
  L27 DatabaseOperations.bulk_batch_size(self, fields, objs)
  L168 DatabaseOperations.no_limit_value(self)
  L74 DatabaseOperations.date_interval_sql(self, timedelta)
  L314 DatabaseOperations.combine_duration_expression(self, connector, sub_expressions)
  L92 DatabaseOperations.datetime_cast_date_sql(self, field_name, tzname)
    calls: DatabaseOperations._convert_tznames_to_sql
  L97 DatabaseOperations.datetime_cast_time_sql(self, field_name, tzname)
    calls: DatabaseOperations._convert_tznames_to_sql
  L81 DatabaseOperations.date_trunc_sql(self, lookup_type, field_name)
  L84 DatabaseOperations.time_trunc_sql(self, lookup_type, field_name)
  L112 DatabaseOperations.time_extract_sql(self, lookup_type, field_name)
  L87 DatabaseOperations._convert_tznames_to_sql(self, tzname)
    called by: DatabaseOperations.datetime_cast_date_sql, DatabaseOperations.datetime_cast_time_sql
  L326 DatabaseOperations.subtract_temporals(self, internal_type, lhs, rhs)
  L66 DatabaseOperations.date_extract_sql(self, lookup_type, field_name)
  L322 DatabaseOperations.integer_field_range(self, internal_type)
  [bridge] L163 DatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
[#4] django/db/backends/sqlite3/creation.py  ◀ GOLD
  L84 DatabaseCreation._destroy_test_db(self, test_database_name, verbosity)  ◀ GOLD
    overrides: BaseDatabaseCreation._destroy_test_db  ◀ GOLD
  L17 DatabaseCreation._get_test_db_name(self)  ◀ GOLD
    called by: DatabaseCreation.test_db_signature, DatabaseCreation._create_test_db [django/db/backends/sqlite3/creation.py]  ◀ GOLD
  L89 DatabaseCreation.test_db_signature(self)  ◀ GOLD
    calls: DatabaseCreation._get_test_db_name, ListMixin.append  ◀ GOLD
  L23 DatabaseCreation._create_test_db(self, verbosity, autoclobber, keepdb=False)  ◀ GOLD
    calls: DatabaseCreation._get_test_db_name, BaseDatabaseCreation.log  ◀ GOLD
    overrides: BaseDatabaseCreation._create_test_db  ◀ GOLD
[#5] django/core/management/sql.py
  L20 emit_pre_migrate_signal(verbosity, interactive, db, **kwargs)
  L37 emit_post_migrate_signal(verbosity, interactive, db, **kwargs)
[#6] django/db/backends/mysql/creation.py
  L20 DatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
    calls: BaseDatabaseCreation._execute_create_test_db, DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py]
    overrides: BaseDatabaseCreation._execute_create_test_db
  L31 DatabaseCreation._clone_test_db(self, suffix, verbosity, keepdb=False)
    calls: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], BaseDatabaseWrapper.cursor
    overrides: BaseDatabaseCreation._clone_test_db
[#7] django/db/backends/base/creation.py
  L159 BaseDatabaseCreation._create_test_db(self, verbosity, autoclobber, keepdb=False)
    calls: BaseDatabaseCreation._execute_create_test_db, BaseDatabaseWrapper.cursor
    called by: BaseDatabaseCreation.create_test_db
  L156 BaseDatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
    called by: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], BaseDatabaseCreation._create_test_db, DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py]
  L267 BaseDatabaseCreation._destroy_test_db(self, test_database_name, verbosity)
    calls: BaseDatabaseWrapper.cursor, BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name
  L33 BaseDatabaseCreation.create_test_db(self, verbosity=1, autoclobber=False, serialize=True, keepdb=False)
    calls: BaseDatabaseCreation._create_test_db, BaseDatabaseCreation.log
  L229 BaseDatabaseCreation._clone_test_db(self, suffix, verbosity, keepdb=False)
  [bridge] L30 BaseDatabaseCreation.log(self, msg)
    called by: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], BaseDatabaseCreation._create_test_db, DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py]
[#8] django/db/backends/sqlite3/introspection.py
  L68 DatabaseIntrospection.get_table_list(self, cursor)
  L78 DatabaseIntrospection.get_table_description(self, cursor, table_name)
    calls: BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name, DatabaseOperations.quote_name [django/db/backends/mysql/operations.py]
  L183 DatabaseIntrospection.get_primary_key_column(self, cursor, table_name)
  L206 DatabaseIntrospection._get_foreign_key_constraints(self, cursor, table_name)
    calls: BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name, DatabaseOperations.quote_name [django/db/backends/mysql/operations.py]
[#9] django/db/backends/base/features.py
  L306 BaseDatabaseFeatures.supports_transactions(self)
    calls: BaseDatabaseWrapper.cursor
[#10] django/db/backends/mysql/base.py
  L70 CursorWrapper.execute(self, query, args=None)
  L235 DatabaseWrapper.init_connection_state(self)
    calls: BaseDatabaseWrapper.cursor, ListMixin.append
[#11] django/db/backends/base/operations.py
  L401 BaseDatabaseOperations.execute_sql_flush(self, using, sql_list)
    calls: BaseDatabaseWrapper.cursor
  L296 BaseDatabaseOperations.prepare_sql_script(self, sql)
  [bridge] L335 BaseDatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
[#12] django/db/backends/postgresql/creation.py
  L36 DatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
    calls: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], BaseDatabaseCreation._execute_create_test_db
    called by: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py]
  L53 DatabaseCreation._clone_test_db(self, suffix, verbosity, keepdb=False)
    calls: DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py], BaseDatabaseWrapper.cursor
    overrides: BaseDatabaseCreation._clone_test_db
[#13] django/contrib/sites/management.py
  L11 create_default_site(app_config, verbosity=2, interactive=True, using=DEFAULT_DB_ALIAS, apps=global_apps, **kwargs)
    calls: RawQuerySet.using, BaseDatabaseWrapper.cursor
[#14] django/db/models/query.py
  L742 QuerySet._raw_delete(self, using)
    calls: SQLUpdateCompiler.execute_sql, SQLInsertCompiler.execute_sql
  L753 QuerySet.update(self, **kwargs)
    calls: SQLUpdateCompiler.execute_sql, SQLInsertCompiler.execute_sql
  L1215 QuerySet._insert(self, objs, fields, returning_fields=None, raw=False, using=None, ignore_conflicts=False)
    calls: SQLUpdateCompiler.execute_sql, SQLInsertCompiler.execute_sql
  L1492 RawQuerySet.using(self, alias)
    called by: create_default_site, Model._save_table
[#15] django/contrib/admin/tests.py
  L128 AdminSeleniumTestCase.get_css_value(self, selector, attribute)
[#16] django/db/backends/mysql/introspection.py
  L64 DatabaseIntrospection.get_table_description(self, cursor, table_name)
    calls: BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name, DatabaseOperations.quote_name [django/db/backends/mysql/operations.py]
[#17] django/db/models/sql/compiler.py
  L1445 SQLUpdateCompiler.execute_sql(self, result_type)
    calls: SQLInsertCompiler.execute_sql
    called by: QuerySet._raw_delete, DeleteQuery.do_query
  L1326 SQLInsertCompiler.execute_sql(self, returning_fields=None)
    called by: QuerySet._raw_delete, SQLUpdateCompiler.execute_sql, DeleteQuery.do_query
[#18] django/db/backends/mysql/features.py
  L56 DatabaseFeatures._mysql_storage_engine(self)
    calls: BaseDatabaseWrapper.cursor
[#19] django/db/models/sql/subqueries.py
  L20 DeleteQuery.do_query(self, table, where, using)
    calls: SQLUpdateCompiler.execute_sql, SQLInsertCompiler.execute_sql
[#20] django/db/backends/oracle/creation.py
  L30 DatabaseCreation._create_test_db(self, verbosity=1, autoclobber=False, keepdb=False)
    calls: DatabaseCreation._handle_objects_preventing_db_destruction, DatabaseCreation._execute_test_db_destruction
    overrides: BaseDatabaseCreation._create_test_db
  L167 DatabaseCreation._destroy_test_db(self, test_database_name, verbosity=1)
    calls: DatabaseCreation._execute_test_db_destruction, BaseDatabaseWrapper.cursor
    overrides: BaseDatabaseCreation._destroy_test_db
  L130 DatabaseCreation._handle_objects_preventing_db_destruction(self, cursor, parameters, verbosity, autoclobber)
    calls: DatabaseCreation._execute_test_db_destruction, BaseDatabaseCreation.log
    called by: DatabaseCreation._create_test_db [django/db/backends/oracle/creation.py]
  L253 DatabaseCreation._execute_test_db_destruction(self, cursor, parameters, verbosity)
    called by: DatabaseCreation._create_test_db [django/db/backends/oracle/creation.py], DatabaseCreation._destroy_test_db [django/db/backends/oracle/creation.py], DatabaseCreation._handle_objects_preventing_db_destruction
[#21] django/db/backends/postgresql/base.py
  L322 CursorDebugWrapper.copy_expert(self, sql, file, *args)
  L326 CursorDebugWrapper.copy_to(self, file, table, *args, **kwargs)
  L281 DatabaseWrapper.is_usable(self)
    calls: BaseDatabaseWrapper.cursor
  L291 DatabaseWrapper._nodb_connection(self)
[#22] django/db/models/base.py
  L750 Model.save_base(self, raw=False, force_insert=False, force_update=False, using=None, update_fields=None)
    calls: Model._save_table
  L829 Model._save_table(self, raw=False, cls=None, force_insert=False, force_update=False, using=None, update_fields=None)
    calls: RawQuerySet.using
    called by: Model.save_base
[#23] django/db/backends/oracle/base.py
  L512 FormatStylePlaceholderCursor.execute(self, query, params=None)
[#24] django/db/backends/base/schema.py
  L121 BaseDatabaseSchemaEditor.execute(self, sql, params=())
    calls: BaseDatabaseWrapper.cursor, ListMixin.append
    called by: BaseDatabaseSchemaEditor.__exit__
  L112 BaseDatabaseSchemaEditor.__exit__(self, exc_type, exc_value, traceback)
    calls: BaseDatabaseSchemaEditor.execute
  [bridge] L144 BaseDatabaseSchemaEditor.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
[#25] django/contrib/admin/checks.py
  L57 check_dependencies(**kwargs)
    calls: ListMixin.append
[#26] django/db/models/sql/query.py
  L91 RawQuery.get_columns(self)
    calls: RawQuery._execute_query
  L120 RawQuery._execute_query(self)
    calls: BaseDatabaseWrapper.cursor
    called by: RawQuery.get_columns, RawQuery.__iter__
  L98 RawQuery.__iter__(self)
    calls: RawQuery._execute_query
[#27] django/apps/config.py
  L13 AppConfig.__init__(self, app_name, app_module)
[#28] django/core/management/commands/makemessages.py
  L633 Command.copy_plural_forms(self, msgs, locale)
    calls: ListMixin.append
[#29] django/core/management/commands/test.py
  L16 Command.run_from_argv(self, argv)
[#30] django/test/testcases.py
  L952 TransactionTestCase._reset_sequences(self, db_name)
    calls: BaseDatabaseWrapper.cursor
  L1015 TransactionTestCase._fixture_teardown(self)
[#31] django/views/debug.py
  L361 ExceptionReporter._get_lines_from_file(self, filename, lineno, context_lines, loader=None, module_name=None)
[#32] django/db/backends/postgresql/introspection.py
  L57 DatabaseIntrospection.get_table_description(self, cursor, table_name)
    calls: BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name, DatabaseOperations.quote_name [django/db/backends/mysql/operations.py]
[#33] django/db/backends/base/base.py
  L650 BaseDatabaseWrapper.execute_wrapper(self, wrapper)
    calls: ListMixin.append
  L305 BaseDatabaseWrapper._savepoint(self, sid)
    calls: BaseDatabaseWrapper.cursor
  [bridge] L258 BaseDatabaseWrapper.cursor(self)
    called by: DatabaseOperations._quote_params_for_last_executed_query, DatabaseOperations.__references_graph, BaseDatabaseCreation._create_test_db
[#34] django/contrib/gis/db/backends/mysql/introspection.py
  L13 MySQLIntrospection.get_geometry_type(self, table_name, description)
    calls: BaseDatabaseWrapper.cursor, BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name
[#35] django/contrib/gis/db/backends/base/features.py
  L87 BaseSpatialFeatures.supports_make_line_aggr(self)
[#36] django/contrib/auth/models.py
  L130 UserManager._create_user(self, username, email, password, **extra_fields)
[#37] django/contrib/staticfiles/management/commands/collectstatic.py
  [bridge] L207 Command.log(self, msg, level=2)
    called by: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py], DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py]
[#38] django/db/backends/mysql/operations.py
  [bridge] L168 DatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
[#39] django/db/backends/oracle/operations.py
  [bridge] L326 DatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
[#40] django/db/backends/postgresql/operations.py
  [bridge] L113 DatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
[#41] django/contrib/gis/geos/mutable_list.py
  [bridge] L185 ListMixin.append(self, val)
    called by: DatabaseCreation.test_db_signature, DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py], BaseDatabaseSchemaEditor.execute
```

## Pure 10k model response

```text
REASONING: The issue arises because the tests are trying to use persistent SQLite databases, which can lead to database locking if multiple tests are running simultaneously. To fix this, we need to ensure that each test uses a separate database connection to avoid locking conflicts.

FILES:
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/creation.py
django/db/backends/sqlite3/introspection.py
django/db/backends/sqlite3/operations.py
django/db/backends/sqlite3/utils.py
django/db/backends/sqlite3/wrappers.py
django/db/backends/sqlite3/__init__.py
django/db/backends/sqlite3/client.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends/sqlite3/base.py
django/db/backends
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
admin_views.test_multidb fails with persistent test SQLite database.
Description
	 
		(last modified by Mariusz Felisiak)
	 
I've tried using persistent SQLite databases for the tests (to make use of
--keepdb), but at least some test fails with:
sqlite3.OperationalError: database is locked
This is not an issue when only using TEST["NAME"] with "default" (which is good enough in terms of performance).
diff --git i/tests/test_sqlite.py w/tests/test_sqlite.py
index f1b65f7d01..9ce4e32e14 100644
--- i/tests/test_sqlite.py
+++ w/tests/test_sqlite.py
@@ -15,9 +15,15 @@
 DATABASES = {
	 'default': {
		 'ENGINE': 'django.db.backends.sqlite3',
+		'TEST': {
+			'NAME': 'test_default.sqlite3'
+		},
	 },
	 'other': {
		 'ENGINE': 'django.db.backends.sqlite3',
+		'TEST': {
+			'NAME': 'test_other.sqlite3'
+		},
	 }
 }
% tests/runtests.py admin_views.test_multidb -v 3 --keepdb --parallel 1
…
Operations to perform:
 Synchronize unmigrated apps: admin_views, auth, contenttypes, messages, sessions, staticfiles
 Apply all migrations: admin, sites
Running pre-migrate handlers for application contenttypes
Running pre-migrate handlers for application auth
Running pre-migrate handlers for application sites
Running pre-migrate handlers for application sessions
Running pre-migrate handlers for application admin
Running pre-migrate handlers for application admin_views
Synchronizing apps without migrations:
 Creating tables...
	Running deferred SQL...
Running migrations:
 No migrations to apply.
Running post-migrate handlers for application contenttypes
Running post-migrate handlers for application auth
Running post-migrate handlers for application sites
Running post-migrate handlers for application sessions
Running post-migrate handlers for application admin
Running post-migrate handlers for application admin_views
System check identified no issues (0 silenced).
ERROR
======================================================================
ERROR: setUpClass (admin_views.test_multidb.MultiDatabaseTests)
----------------------------------------------------------------------
Traceback (most recent call last):
 File "…/Vcs/django/django/db/backends/utils.py", line 84, in _execute
	return self.cursor.execute(sql, params)
 File "…/Vcs/django/django/db/backends/sqlite3/base.py", line 391, in execute
	return Database.Cursor.execute(self, query, params)
sqlite3.OperationalError: database is locked
The above exception was the direct cause of the following exception:
Traceback (most recent call last):
 File "…/Vcs/django/django/test/testcases.py", line 1137, in setUpClass
	cls.setUpTestData()
 File "…/Vcs/django/tests/admin_views/test_multidb.py", line 40, in setUpTestData
	username='admin', password='something', email='test@test.org',
 File "…/Vcs/django/django/contrib/auth/models.py", line 158, in create_superuser
	return self._create_user(username, email, password, **extra_fields)
 File "…/Vcs/django/django/contrib/auth/models.py", line 141, in _create_user
	user.save(using=self._db)
 File "…/Vcs/django/django/contrib/auth/base_user.py", line 66, in save
	super().save(*args, **kwargs)
 File "…/Vcs/django/django/db/models/base.py", line 741, in save
	force_update=force_update, update_fields=update_fields)
 File "…/Vcs/django/django/db/models/base.py", line 779, in save_base
	force_update, using, update_fields,
 File "…/Vcs/django/django/db/models/base.py", line 870, in _save_table
	result = self._do_insert(cls._base_manager, using, fields, update_pk, raw)
 File "…/Vcs/django/django/db/models/base.py", line 908, in _do_insert
	using=using, raw=raw)
 File "…/Vcs/django/django/db/models/manager.py", line 82, in manager_method
	return getattr(self.get_queryset(), name)(*args, **kwargs)
 File "…/Vcs/django/django/db/models/query.py", line 1175, in _insert
	return query.get_compiler(using=using).execute_sql(return_id)
 File "…/Vcs/django/django/db/models/sql/compiler.py", line 1321, in execute_sql
	cursor.execute(sql, params)
 File "…/Vcs/django/django/db/backends/utils.py", line 67, in execute
	return self._execute_with_wrappers(sql, params, many=False, executor=self._execute)
 File "…/Vcs/django/django/db/backends/utils.py", line 76, in _execute_with_wrappers
	return executor(sql, params, many, context)
 File "…/Vcs/django/django/db/backends/utils.py", line 84, in _execute
	return self.cursor.execute(sql, params)
 File "…/Vcs/django/django/db/utils.py", line 89, in __exit__
	raise dj_exc_value.with_traceback(traceback) from exc_value
 File "…/Vcs/django/django/db/backends/utils.py", line 84, in _execute
	return self.cursor.execute(sql, params)
 File "…/Vcs/django/django/db/backends/sqlite3/base.py", line 391, in execute
	return Database.Cursor.execute(self, query, params)
django.db.utils.OperationalError: database is locked

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
django/db/backends/sqlite3/base.py
  L397 SQLiteCursorWrapper.execute(self, query, params=None)
    calls: SQLiteCursorWrapper.convert_query
  L375 DatabaseWrapper._start_transaction_under_autocommit(self)
    calls: BaseDatabaseWrapper.cursor
  L298 DatabaseWrapper.enable_constraint_checking(self)
    calls: BaseDatabaseWrapper.cursor
  L257 DatabaseWrapper.create_cursor(self, name=None)
    calls: BaseDatabaseWrapper.cursor
  L289 DatabaseWrapper.disable_constraint_checking(self)
    calls: BaseDatabaseWrapper.cursor
  L403 SQLiteCursorWrapper.executemany(self, query, param_list)
    calls: SQLiteCursorWrapper.convert_query, CursorWrapper.executemany
  L407 SQLiteCursorWrapper.convert_query(self, query)
    called by: SQLiteCursorWrapper.execute, SQLiteCursorWrapper.executemany
  L372 DatabaseWrapper.is_usable(self)
  L384 DatabaseWrapper.is_in_memory_db(self)
  L277 DatabaseWrapper._set_autocommit(self, autocommit)
  L64 check_sqlite_version()
django/db/backends/utils.py
  L67 CursorWrapper.execute(self, sql, params=None)
    calls: CursorWrapper._execute_with_wrappers
  L73 CursorWrapper._execute_with_wrappers(self, sql, params, many, executor)
    called by: CursorWrapper.execute [django/db/backends/utils.py], CursorWrapper.executemany
  L79 CursorWrapper._execute(self, sql, params, *ignored_wrapper_args)
  L98 CursorDebugWrapper.execute(self, sql, params=None)
    overrides: CursorWrapper.execute [django/db/backends/utils.py], CursorWrapper.execute [django/db/backends/mysql/base.py]
  L70 CursorWrapper.executemany(self, sql, param_list)
    calls: CursorWrapper._execute_with_wrappers
    called by: SQLiteCursorWrapper.executemany
django/db/backends/sqlite3/operations.py
  L118 DatabaseOperations._quote_params_for_last_executed_query(self, params)
    calls: BaseDatabaseWrapper.cursor
    called by: DatabaseOperations.last_executed_query
  L171 DatabaseOperations.__references_graph(self, table_name)
    calls: BaseDatabaseWrapper.cursor
  L145 DatabaseOperations.last_executed_query(self, cursor, sql, params)
    calls: DatabaseOperations._quote_params_for_last_executed_query
  L191 DatabaseOperations._references_graph(self)
  L77 DatabaseOperations.format_for_duration_arithmetic(self, sql)
  L301 DatabaseOperations.bulk_insert_sql(self, fields, placeholder_rows)
  L115 DatabaseOperations.pk_default_value(self)
  L27 DatabaseOperations.bulk_batch_size(self, fields, objs)
  L168 DatabaseOperations.no_limit_value(self)
  L74 DatabaseOperations.date_interval_sql(self, timedelta)
  L314 DatabaseOperations.combine_duration_expression(self, connector, sub_expressions)
  L92 DatabaseOperations.datetime_cast_date_sql(self, field_name, tzname)
    calls: DatabaseOperations._convert_tznames_to_sql
  L97 DatabaseOperations.datetime_cast_time_sql(self, field_name, tzname)
    calls: DatabaseOperations._convert_tznames_to_sql
  L81 DatabaseOperations.date_trunc_sql(self, lookup_type, field_name)
  L84 DatabaseOperations.time_trunc_sql(self, lookup_type, field_name)
  L112 DatabaseOperations.time_extract_sql(self, lookup_type, field_name)
  L87 DatabaseOperations._convert_tznames_to_sql(self, tzname)
    called by: DatabaseOperations.datetime_cast_date_sql, DatabaseOperations.datetime_cast_time_sql
  L326 DatabaseOperations.subtract_temporals(self, internal_type, lhs, rhs)
  L66 DatabaseOperations.date_extract_sql(self, lookup_type, field_name)
  L322 DatabaseOperations.integer_field_range(self, internal_type)
  [bridge] L163 DatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
django/db/backends/sqlite3/creation.py
  L84 DatabaseCreation._destroy_test_db(self, test_database_name, verbosity)
    overrides: BaseDatabaseCreation._destroy_test_db
  L17 DatabaseCreation._get_test_db_name(self)
    called by: DatabaseCreation.test_db_signature, DatabaseCreation._create_test_db [django/db/backends/sqlite3/creation.py]
  L89 DatabaseCreation.test_db_signature(self)
    calls: DatabaseCreation._get_test_db_name, ListMixin.append
  L23 DatabaseCreation._create_test_db(self, verbosity, autoclobber, keepdb=False)
    calls: DatabaseCreation._get_test_db_name, BaseDatabaseCreation.log
    overrides: BaseDatabaseCreation._create_test_db
django/core/management/sql.py
  L20 emit_pre_migrate_signal(verbosity, interactive, db, **kwargs)
  L37 emit_post_migrate_signal(verbosity, interactive, db, **kwargs)
django/db/backends/mysql/creation.py
  L20 DatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
    calls: BaseDatabaseCreation._execute_create_test_db, DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py]
    overrides: BaseDatabaseCreation._execute_create_test_db
  L31 DatabaseCreation._clone_test_db(self, suffix, verbosity, keepdb=False)
    calls: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], BaseDatabaseWrapper.cursor
    overrides: BaseDatabaseCreation._clone_test_db
django/db/backends/base/creation.py
  L159 BaseDatabaseCreation._create_test_db(self, verbosity, autoclobber, keepdb=False)
    calls: BaseDatabaseCreation._execute_create_test_db, BaseDatabaseWrapper.cursor
    called by: BaseDatabaseCreation.create_test_db
  L156 BaseDatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
    called by: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], BaseDatabaseCreation._create_test_db, DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py]
  L267 BaseDatabaseCreation._destroy_test_db(self, test_database_name, verbosity)
    calls: BaseDatabaseWrapper.cursor, BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name
  L33 BaseDatabaseCreation.create_test_db(self, verbosity=1, autoclobber=False, serialize=True, keepdb=False)
    calls: BaseDatabaseCreation._create_test_db, BaseDatabaseCreation.log
  L229 BaseDatabaseCreation._clone_test_db(self, suffix, verbosity, keepdb=False)
  [bridge] L30 BaseDatabaseCreation.log(self, msg)
    called by: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], BaseDatabaseCreation._create_test_db, DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py]
django/db/backends/sqlite3/introspection.py
  L68 DatabaseIntrospection.get_table_list(self, cursor)
  L78 DatabaseIntrospection.get_table_description(self, cursor, table_name)
    calls: BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name, DatabaseOperations.quote_name [django/db/backends/mysql/operations.py]
  L183 DatabaseIntrospection.get_primary_key_column(self, cursor, table_name)
  L206 DatabaseIntrospection._get_foreign_key_constraints(self, cursor, table_name)
    calls: BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name, DatabaseOperations.quote_name [django/db/backends/mysql/operations.py]
django/db/backends/base/features.py
  L306 BaseDatabaseFeatures.supports_transactions(self)
    calls: BaseDatabaseWrapper.cursor
django/db/backends/mysql/base.py
  L70 CursorWrapper.execute(self, query, args=None)
  L235 DatabaseWrapper.init_connection_state(self)
    calls: BaseDatabaseWrapper.cursor, ListMixin.append
django/db/backends/base/operations.py
  L401 BaseDatabaseOperations.execute_sql_flush(self, using, sql_list)
    calls: BaseDatabaseWrapper.cursor
  L296 BaseDatabaseOperations.prepare_sql_script(self, sql)
  [bridge] L335 BaseDatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
django/db/backends/postgresql/creation.py
  L36 DatabaseCreation._execute_create_test_db(self, cursor, parameters, keepdb=False)
    calls: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], BaseDatabaseCreation._execute_create_test_db
    called by: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py]
  L53 DatabaseCreation._clone_test_db(self, suffix, verbosity, keepdb=False)
    calls: DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py], BaseDatabaseWrapper.cursor
    overrides: BaseDatabaseCreation._clone_test_db
django/contrib/sites/management.py
  L11 create_default_site(app_config, verbosity=2, interactive=True, using=DEFAULT_DB_ALIAS, apps=global_apps, **kwargs)
    calls: RawQuerySet.using, BaseDatabaseWrapper.cursor
django/db/models/query.py
  L742 QuerySet._raw_delete(self, using)
    calls: SQLUpdateCompiler.execute_sql, SQLInsertCompiler.execute_sql
  L753 QuerySet.update(self, **kwargs)
    calls: SQLUpdateCompiler.execute_sql, SQLInsertCompiler.execute_sql
  L1215 QuerySet._insert(self, objs, fields, returning_fields=None, raw=False, using=None, ignore_conflicts=False)
    calls: SQLUpdateCompiler.execute_sql, SQLInsertCompiler.execute_sql
  L1492 RawQuerySet.using(self, alias)
    called by: create_default_site, Model._save_table
django/contrib/admin/tests.py
  L128 AdminSeleniumTestCase.get_css_value(self, selector, attribute)
django/db/backends/mysql/introspection.py
  L64 DatabaseIntrospection.get_table_description(self, cursor, table_name)
    calls: BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name, DatabaseOperations.quote_name [django/db/backends/mysql/operations.py]
django/db/models/sql/compiler.py
  L1445 SQLUpdateCompiler.execute_sql(self, result_type)
    calls: SQLInsertCompiler.execute_sql
    called by: QuerySet._raw_delete, DeleteQuery.do_query
  L1326 SQLInsertCompiler.execute_sql(self, returning_fields=None)
    called by: QuerySet._raw_delete, SQLUpdateCompiler.execute_sql, DeleteQuery.do_query
django/db/backends/mysql/features.py
  L56 DatabaseFeatures._mysql_storage_engine(self)
    calls: BaseDatabaseWrapper.cursor
django/db/models/sql/subqueries.py
  L20 DeleteQuery.do_query(self, table, where, using)
    calls: SQLUpdateCompiler.execute_sql, SQLInsertCompiler.execute_sql
django/db/backends/oracle/creation.py
  L30 DatabaseCreation._create_test_db(self, verbosity=1, autoclobber=False, keepdb=False)
    calls: DatabaseCreation._handle_objects_preventing_db_destruction, DatabaseCreation._execute_test_db_destruction
    overrides: BaseDatabaseCreation._create_test_db
  L167 DatabaseCreation._destroy_test_db(self, test_database_name, verbosity=1)
    calls: DatabaseCreation._execute_test_db_destruction, BaseDatabaseWrapper.cursor
    overrides: BaseDatabaseCreation._destroy_test_db
  L130 DatabaseCreation._handle_objects_preventing_db_destruction(self, cursor, parameters, verbosity, autoclobber)
    calls: DatabaseCreation._execute_test_db_destruction, BaseDatabaseCreation.log
    called by: DatabaseCreation._create_test_db [django/db/backends/oracle/creation.py]
  L253 DatabaseCreation._execute_test_db_destruction(self, cursor, parameters, verbosity)
    called by: DatabaseCreation._create_test_db [django/db/backends/oracle/creation.py], DatabaseCreation._destroy_test_db [django/db/backends/oracle/creation.py], DatabaseCreation._handle_objects_preventing_db_destruction
django/db/backends/postgresql/base.py
  L322 CursorDebugWrapper.copy_expert(self, sql, file, *args)
  L326 CursorDebugWrapper.copy_to(self, file, table, *args, **kwargs)
  L281 DatabaseWrapper.is_usable(self)
    calls: BaseDatabaseWrapper.cursor
  L291 DatabaseWrapper._nodb_connection(self)
django/db/models/base.py
  L750 Model.save_base(self, raw=False, force_insert=False, force_update=False, using=None, update_fields=None)
    calls: Model._save_table
  L829 Model._save_table(self, raw=False, cls=None, force_insert=False, force_update=False, using=None, update_fields=None)
    calls: RawQuerySet.using
    called by: Model.save_base
django/db/backends/oracle/base.py
  L512 FormatStylePlaceholderCursor.execute(self, query, params=None)
django/db/backends/base/schema.py
  L121 BaseDatabaseSchemaEditor.execute(self, sql, params=())
    calls: BaseDatabaseWrapper.cursor, ListMixin.append
    called by: BaseDatabaseSchemaEditor.__exit__
  L112 BaseDatabaseSchemaEditor.__exit__(self, exc_type, exc_value, traceback)
    calls: BaseDatabaseSchemaEditor.execute
  [bridge] L144 BaseDatabaseSchemaEditor.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
django/contrib/admin/checks.py
  L57 check_dependencies(**kwargs)
    calls: ListMixin.append
django/db/models/sql/query.py
  L91 RawQuery.get_columns(self)
    calls: RawQuery._execute_query
  L120 RawQuery._execute_query(self)
    calls: BaseDatabaseWrapper.cursor
    called by: RawQuery.get_columns, RawQuery.__iter__
  L98 RawQuery.__iter__(self)
    calls: RawQuery._execute_query
django/apps/config.py
  L13 AppConfig.__init__(self, app_name, app_module)
django/core/management/commands/makemessages.py
  L633 Command.copy_plural_forms(self, msgs, locale)
    calls: ListMixin.append
django/core/management/commands/test.py
  L16 Command.run_from_argv(self, argv)
django/test/testcases.py
  L952 TransactionTestCase._reset_sequences(self, db_name)
    calls: BaseDatabaseWrapper.cursor
  L1015 TransactionTestCase._fixture_teardown(self)
django/views/debug.py
  L361 ExceptionReporter._get_lines_from_file(self, filename, lineno, context_lines, loader=None, module_name=None)
django/db/backends/postgresql/introspection.py
  L57 DatabaseIntrospection.get_table_description(self, cursor, table_name)
    calls: BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name, DatabaseOperations.quote_name [django/db/backends/mysql/operations.py]
django/db/backends/base/base.py
  L650 BaseDatabaseWrapper.execute_wrapper(self, wrapper)
    calls: ListMixin.append
  L305 BaseDatabaseWrapper._savepoint(self, sid)
    calls: BaseDatabaseWrapper.cursor
  [bridge] L258 BaseDatabaseWrapper.cursor(self)
    called by: DatabaseOperations._quote_params_for_last_executed_query, DatabaseOperations.__references_graph, BaseDatabaseCreation._create_test_db
django/contrib/gis/db/backends/mysql/introspection.py
  L13 MySQLIntrospection.get_geometry_type(self, table_name, description)
    calls: BaseDatabaseWrapper.cursor, BaseDatabaseOperations.quote_name, BaseDatabaseSchemaEditor.quote_name
django/contrib/gis/db/backends/base/features.py
  L87 BaseSpatialFeatures.supports_make_line_aggr(self)
django/contrib/auth/models.py
  L130 UserManager._create_user(self, username, email, password, **extra_fields)
django/contrib/staticfiles/management/commands/collectstatic.py
  [bridge] L207 Command.log(self, msg, level=2)
    called by: DatabaseCreation._execute_create_test_db [django/db/backends/mysql/creation.py], DatabaseCreation._execute_create_test_db [django/db/backends/postgresql/creation.py], DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py]
django/db/backends/mysql/operations.py
  [bridge] L168 DatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
django/db/backends/oracle/operations.py
  [bridge] L326 DatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
django/db/backends/postgresql/operations.py
  [bridge] L113 DatabaseOperations.quote_name(self, name)
    called by: BaseDatabaseCreation._create_test_db, DatabaseCreation._clone_test_db [django/db/backends/mysql/creation.py], DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py]
django/contrib/gis/geos/mutable_list.py
  [bridge] L185 ListMixin.append(self, val)
    called by: DatabaseCreation.test_db_signature, DatabaseIntrospection.get_table_description [django/db/backends/mysql/introspection.py], BaseDatabaseSchemaEditor.execute
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
