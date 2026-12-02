# pallets__flask-4992 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `src/flask/config.py` |
| Gold in BM25 view | ✅ #1 of 19 files |
| View tokens | 4125 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `src/flask/config.py` |
| SWE-agent `none` | ✅ | submitted | 7 | `src/flask/config.py` |
| SWE-agent `mask` | ✅ | submitted | 5 | `src/flask/config.py` |
| SWE-agent `custom` | ✅ | submitted | 6 | `src/flask/config.py` |

## Issue

````text
Add a file mode parameter to flask.Config.from_file()
Python 3.11 introduced native TOML support with the `tomllib` package. This could work nicely with the `flask.Config.from_file()` method as an easy way to load TOML config files:

```python
app.config.from_file("config.toml", tomllib.load)
```

However, `tomllib.load()` takes an object readable in binary mode, while `flask.Config.from_file()` opens a file in text mode, resulting in this error:

```
TypeError: File must be opened in binary mode, e.g. use `open('foo.toml', 'rb')`
```

We can get around this with a more verbose expression, like loading from a file opened with the built-in `open()` function and passing the `dict` to `app.Config.from_mapping()`:

```python
# We have to repeat the path joining that from_file() does
with open(os.path.join(app.config.root_path, "config.toml"), "rb") as file:
    app.config.from_mapping(tomllib.load(file))
```

But adding a file mode parameter to `flask.Config.from_file()` would enable the use of a simpler expression. E.g.:

```python
app.config.from_file("config.toml", tomllib.load, mode="b")
```


````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] src/flask/config.py  ◀ GOLD
  L232 Config.from_file(self, filename: str, load: t.Callable[[t.IO[t.Any]], t.Mapping], silent: bool=False) -> bool  ◀ GOLD
    calls: load, Config.from_mapping  ◀ GOLD
  L165 Config.from_pyfile(self, filename: str, silent: bool=False) -> bool  ◀ GOLD
    calls: Config.from_object  ◀ GOLD
    called by: Config.from_envvar, create_app [examples/tutorial/flaskr/__init__.py]  ◀ GOLD
  L77 Config.from_envvar(self, variable_name: str, silent: bool=False) -> bool  ◀ GOLD
    calls: Config.from_pyfile, _AppCtxGlobals.get, Scaffold.get  ◀ GOLD
  L194 Config.from_object(self, obj: t.Union[object, str]) -> None  ◀ GOLD
    called by: Config.from_pyfile  ◀ GOLD
  L101 Config.from_prefixed_env(self, prefix: str='FLASK', *, loads: t.Callable[[str], t.Any]=json.loads) -> bool  ◀ GOLD
    calls: loads  ◀ GOLD
    called by: create_app [examples/celery/src/task_app/__init__.py]  ◀ GOLD
  L275 Config.from_mapping(self, mapping: t.Optional[t.Mapping[str, t.Any]]=None, **kwargs: t.Any) -> bool  ◀ GOLD
    called by: Config.from_file, create_app [examples/tutorial/flaskr/__init__.py], create_app [examples/celery/src/task_app/__init__.py]  ◀ GOLD
  L294 Config.get_namespace(self, namespace: str, lowercase: bool=True, trim_namespace: bool=True) -> t.Dict[str, t.Any]  ◀ GOLD
  L73 Config.__init__(self, root_path: str, defaults: t.Optional[dict]=None) -> None  ◀ GOLD
[#2] src/flask/scaffold.py
  L333 Scaffold.open_resource(self, resource: str, mode: str='rb') -> t.IO[t.AnyStr]
  L278 Scaffold.get_send_file_max_age(self, filename: t.Optional[str]) -> t.Optional[int]
    called by: Scaffold.send_static_file
  L302 Scaffold.send_static_file(self, filename: str) -> 'Response'
    calls: send_from_directory, Scaffold.get_send_file_max_age
    called by: Flask.__init__
  L321 Scaffold.jinja_loader(self) -> t.Optional[FileSystemLoader]
  L532 Scaffold.before_request(self, f: T_before_request) -> T_before_request
    calls: _AppCtxGlobals.setdefault, SecureCookieSession.setdefault
  L815 _find_package_path(import_name)
    called by: find_package
  L76 Scaffold.__init__(self, import_name: str, static_folder: t.Optional[t.Union[str, os.PathLike]]=None, static_url_path: t.Optional[str]=None, template_folder: t.Optional[t.Union[str, os.PathLike]]=None, root_path: t.Optional[str]=None)
    calls: get_root_path
  L440 Scaffold.add_url_rule(self, rule: str, endpoint: t.Optional[str]=None, view_func: t.Optional[ft.RouteCallable]=None, provide_automatic_options: t.Optional[bool]=None, **options: t.Any) -> None
    called by: create_app [examples/tutorial/flaskr/__init__.py]
  L883 find_package(import_name: str)
    calls: _find_package_path
    called by: Flask.auto_find_instance_path
  L670 Scaffold.errorhandler(self, code_or_exception: t.Union[t.Type[Exception], int]) -> t.Callable[[T_error_handler], T_error_handler]
  L631 Scaffold.url_value_preprocessor(self, f: T_url_value_preprocessor) -> T_url_value_preprocessor
  L580 Scaffold.teardown_request(self, f: T_teardown) -> T_teardown
    calls: _AppCtxGlobals.setdefault, SecureCookieSession.setdefault
  [bridge] L368 Scaffold.get(self, rule: str, **options: t.Any) -> t.Callable[[T_route], T_route]
    called by: Flask.run, Config.from_envvar, get_root_path
[#3] src/flask/json/__init__.py
  L108 load(fp: t.IO[t.AnyStr], **kwargs: t.Any) -> t.Any
    calls: JSONProvider.load
    called by: Config.from_file, FlaskGroup._load_plugin_commands
  L47 dump(obj: t.Any, fp: t.IO[str], **kwargs: t.Any) -> None
    calls: JSONProvider.dump, _AppCtxGlobals.setdefault, SecureCookieSession.setdefault
  L138 jsonify(*args: t.Any, **kwargs: t.Any) -> Response
  L77 loads(s: str | bytes, **kwargs: t.Any) -> t.Any
    called by: Config.from_prefixed_env, SecureCookieSessionInterface.open_session
[#4] src/flask/app.py
  L648 Flask.open_instance_resource(self, resource: str, mode: str='rb') -> t.IO[t.AnyStr]
  L786 Flask.run(self, host: t.Optional[str]=None, port: t.Optional[int]=None, debug: t.Optional[bool]=None, load_dotenv: bool=True, **options: t.Any) -> None
    calls: load_dotenv, show_server_banner
    called by: celery_init_app
  L607 Flask.make_config(self, instance_relative: bool=False) -> Config
    calls: get_debug_flag
    called by: Flask.__init__
  L367 Flask.__init__(self, import_name: str, static_url_path: t.Optional[str]=None, static_folder: t.Optional[t.Union[str, os.PathLike]]='static', static_host: t.Optional[str]=None, host_matching: bool=False, subdomain_matching: bool=False, template_folder: t.Optional[t.Union[str, os.PathLike]]='templates', instance_path: t.Optional[str]=None, instance_relative_config: bool=False, root_path: t.Optional[str]=None)
    calls: Flask.make_config, Scaffold.send_static_file, Flask.auto_find_instance_path
  L767 Flask.debug(self) -> bool
  L535 Flask.name(self) -> str
  L635 Flask.auto_find_instance_path(self) -> str
    calls: find_package
    called by: Flask.__init__
  L660 Flask.create_jinja_environment(self) -> Environment
    calls: update
  L1871 Flask.create_url_adapter(self, request: t.Optional[Request]) -> t.Optional[MapAdapter]
    called by: Flask.url_for
  L1331 Flask.handle_user_exception(self, e: Exception) -> t.Union[HTTPException, ft.ResponseReturnValue]
    calls: Flask.trap_http_exception, Flask.ensure_sync
  L1296 Flask.trap_http_exception(self, e: Exception) -> bool
    called by: Flask.handle_user_exception
  L1363 Flask.handle_exception(self, e: Exception) -> Response
    calls: Flask.finalize_request, Flask.ensure_sync
    called by: Flask.wsgi_app
  L909 Flask.test_client(self, use_cookies: bool=True, **kwargs: t.Any) -> 'FlaskClient'
  L1570 Flask.async_to_sync(self, func: t.Callable[..., t.Coroutine]) -> t.Callable[..., t.Any]
    called by: Flask.ensure_sync
  L726 Flask.update_template_context(self, context: dict) -> None
    calls: update
  L2118 Flask.test_request_context(self, *args: t.Any, **kwargs: t.Any) -> RequestContext
    called by: FlaskClient.session_transaction
  L1504 Flask.finalize_request(self, rv: t.Union[ft.ResponseReturnValue, HTTPException], from_error_handler: bool=False) -> Response
    calls: Flask.make_response
    called by: Flask.handle_exception
  L1593 Flask.url_for(self, endpoint: str, *, _anchor: t.Optional[str]=None, _method: t.Optional[str]=None, _scheme: t.Optional[str]=None, _external: t.Optional[bool]=None, **values: t.Any) -> str
    calls: Flask.create_url_adapter, _AppCtxGlobals.get
    called by: url_for
  L552 Flask.logger(self) -> logging.Logger
  L1433 Flask.raise_routing_exception(self, request: Request) -> 'te.NoReturn'
  L2174 Flask.wsgi_app(self, environ: dict, start_response: t.Callable) -> t.Any
    calls: Flask.handle_exception, RequestContext.push, _AppCtxGlobals.get
  L1731 Flask.make_response(self, rv: ft.ResponseReturnValue) -> Response
    calls: update
    called by: Flask.finalize_request, make_response
  [bridge] L1556 Flask.ensure_sync(self, func: t.Callable) -> t.Callable
    calls: Flask.async_to_sync
    called by: Flask.handle_user_exception, Flask.handle_exception
[#5] src/flask/helpers.py
  L519 send_from_directory(directory: t.Union[os.PathLike, str], path: t.Union[os.PathLike, str], **kwargs: t.Any) -> 'Response'
    calls: _prepare_send_file_kwargs
    called by: Scaffold.send_static_file
  L391 send_file(path_or_file: t.Union[os.PathLike, str, t.BinaryIO], mimetype: t.Optional[str]=None, as_attachment: bool=False, download_name: t.Optional[str]=None, conditional: bool=True, etag: t.Union[bool, str]=True, last_modified: t.Optional[t.Union[datetime, int, float]]=None, max_age: t.Optional[t.Union[int, t.Callable[[t.Optional[str]], t.Optional[int]]]]=None) -> 'Response'
    calls: _prepare_send_file_kwargs
  L562 get_root_path(import_name: str) -> str
    calls: _AppCtxGlobals.get, Scaffold.get
    called by: Scaffold.__init__
  L378 _prepare_send_file_kwargs(**kwargs: t.Any) -> t.Dict[str, t.Any]
    calls: _AppCtxGlobals.get
    called by: send_from_directory, send_file
  L282 get_template_attribute(template_name: str, attribute: str) -> t.Any
  L51 stream_with_context(generator_or_function: t.Union[t.Iterator[t.AnyStr], t.Callable[..., t.Iterator[t.AnyStr]]]) -> t.Iterator[t.AnyStr]
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
  L130 make_response(*args: t.Any) -> 'Response'
    calls: Flask.make_response
  L304 flash(message: str, category: str='message') -> None
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
  L179 url_for(endpoint: str, *, _anchor: t.Optional[str]=None, _method: t.Optional[str]=None, _scheme: t.Optional[str]=None, _external: t.Optional[bool]=None, **values: t.Any) -> str
    calls: Flask.url_for
    called by: update
  [bridge] L28 get_debug_flag() -> bool
    called by: Flask.run, Flask.make_config, ScriptInfo.load_app
[#6] examples/tutorial/flaskr/__init__.py
  L6 create_app(test_config=None)
    calls: Config.from_pyfile, Config.from_mapping
    called by: ScriptInfo.load_app
[#7] src/flask/sessions.py
  L183 SessionInterface.get_cookie_domain(self, app: 'Flask') -> t.Optional[str]
    calls: SessionInterface.get_cookie_path
    called by: SecureCookieSessionInterface.save_session
  L241 SessionInterface.get_cookie_path(self, app: 'Flask') -> str
    called by: SessionInterface.get_cookie_domain, SecureCookieSessionInterface.save_session
  L297 SessionInterface.open_session(self, app: 'Flask', request: 'Request') -> t.Optional[SessionMixin]
    called by: FlaskClient.session_transaction, RequestContext.push
  L249 SessionInterface.get_cookie_httponly(self, app: 'Flask') -> bool
    called by: SecureCookieSessionInterface.save_session
  L281 SessionInterface.should_set_cookie(self, app: 'Flask', session: SessionMixin) -> bool
    called by: SecureCookieSessionInterface.save_session
  L179 SessionInterface.get_cookie_name(self, app: 'Flask') -> str
    called by: SecureCookieSessionInterface.save_session, SecureCookieSessionInterface.open_session
  L262 SessionInterface.get_cookie_samesite(self, app: 'Flask') -> str
    called by: SecureCookieSessionInterface.save_session
  L256 SessionInterface.get_cookie_secure(self, app: 'Flask') -> bool
    called by: SecureCookieSessionInterface.save_session
  L158 SessionInterface.make_null_session(self, app: 'Flask') -> NullSession
    called by: RequestContext.push
  [bridge] L82 SecureCookieSession.get(self, key: str, default: t.Any=None) -> t.Any
    called by: Flask.run, Config.from_envvar, get_root_path
  [bridge] L376 SecureCookieSessionInterface.save_session(self, app: 'Flask', session: SessionMixin, response: 'Response') -> None
    calls: SessionInterface.get_cookie_domain, SessionInterface.get_cookie_path
    called by: FlaskClient.session_transaction
  [bridge] L86 SecureCookieSession.setdefault(self, key: str, default: t.Any=None) -> t.Any
    called by: Flask.run, dump, Scaffold.before_request
  [bridge] L360 SecureCookieSessionInterface.open_session(self, app: 'Flask', request: 'Request') -> t.Optional[SecureCookieSession]
    calls: SessionInterface.get_cookie_name
    called by: FlaskClient.session_transaction
    overrides: SessionInterface.open_session
[#8] src/flask/cli.py
  L654 load_dotenv(path: str | os.PathLike | None=None) -> bool
    called by: Flask.run, _env_file_callback, FlaskGroup.make_context
  L446 _env_file_callback(ctx: click.Context, param: click.Option, value: str | None) -> str | None
    calls: load_dotenv
  L612 FlaskGroup.make_context(self, info_name: str | None, args: list[str], parent: click.Context | None=None, **extra: t.Any) -> click.Context
    calls: load_dotenv
  L941 shell_command() -> None
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
  L111 find_app_by_string(module, app_name)
  L636 FlaskGroup.parse_args(self, ctx: click.Context, args: list[str]) -> list[str]
  L292 ScriptInfo.load_app(self) -> Flask
    calls: create_app [examples/tutorial/flaskr/__init__.py], create_app [examples/celery/src/task_app/__init__.py]
    called by: FlaskGroup.get_command
  L510 FlaskGroup.__init__(self, add_default_commands: bool=True, create_app: t.Callable[..., Flask] | None=None, add_version_option: bool=True, load_dotenv: bool=True, set_debug_flag: bool=True, **extra: t.Any) -> None
    calls: _AppCtxGlobals.setdefault, SecureCookieSession.setdefault
  L547 FlaskGroup._load_plugin_commands(self)
    calls: load, JSONProvider.load
    called by: FlaskGroup.get_command
  L564 FlaskGroup.get_command(self, ctx, name)
    calls: ScriptInfo.load_app, FlaskGroup._load_plugin_commands
  L877 run_command(info, host, port, reload, debugger, with_threads, cert, extra_files, exclude_patterns)
    calls: ScriptInfo.load_app, show_server_banner, get_debug_flag
  L32 find_best_app(module)
  L591 FlaskGroup.list_commands(self, ctx)
    calls: ScriptInfo.load_app, FlaskGroup._load_plugin_commands, update
  L337 with_appcontext(f)
    calls: ScriptInfo.load_app
  L715 show_server_banner(debug, app_import_path)
    called by: Flask.run, run_command
  L740 CertParamType.convert(self, value, param, ctx)
  L187 prepare_import(path)
    called by: ScriptInfo.load_app
[#9] src/flask/json/provider.py
  L66 JSONProvider.load(self, fp: t.IO[t.AnyStr], **kwargs: t.Any) -> t.Any
    called by: load, FlaskGroup._load_plugin_commands
  L48 JSONProvider.dump(self, obj: t.Any, fp: t.IO[str], **kwargs: t.Any) -> None
    called by: dump
[#10] src/flask/debughelpers.py
  L19 DebugFilesKeyError.__init__(self, request, key)
[#11] src/flask/wrappers.py
  L111 Request._load_form_data(self) -> None
  L161 Response.max_cookie_size(self) -> int
  L53 Request.max_content_length(self) -> t.Optional[int]
[#12] examples/celery/src/task_app/__init__.py
  L7 create_app() -> Flask
    calls: Config.from_prefixed_env, Config.from_mapping
    called by: ScriptInfo.load_app
  L29 celery_init_app(app: Flask) -> Celery
    calls: Flask.run
    called by: create_app [examples/celery/src/task_app/__init__.py]
[#13] src/flask/testing.py
  L121 FlaskClient.session_transaction(self, *args: t.Any, **kwargs: t.Any) -> t.Generator[SessionMixin, None, None]
    calls: SessionInterface.open_session, Flask.test_request_context, _AppCtxGlobals.get
  L85 EnvironBuilder.json_dumps(self, obj: t.Any, **kwargs: t.Any) -> str
  L45 EnvironBuilder.__init__(self, app: 'Flask', path: str='/', base_url: t.Optional[str]=None, subdomain: t.Optional[str]=None, url_scheme: t.Optional[str]=None, *args: t.Any, **kwargs: t.Any) -> None
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
[#14] src/flask/logging.py
  L14 wsgi_errors_stream() -> t.TextIO
[#15] examples/tutorial/flaskr/db.py
  L8 get_db()
    called by: load_logged_in_user, update
[#16] src/flask/ctx.py
  L356 RequestContext.push(self) -> None
    calls: SessionInterface.open_session, SessionInterface.make_null_session
    called by: Flask.wsgi_app
  L146 copy_current_request_context(f: t.Callable) -> t.Callable
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
  [bridge] L63 _AppCtxGlobals.get(self, name: str, default: t.Optional[t.Any]=None) -> t.Any
    called by: Flask.run, Config.from_envvar, get_root_path
  [bridge] L88 _AppCtxGlobals.setdefault(self, name: str, default: t.Any=None) -> t.Any
    called by: Flask.run, dump, Scaffold.before_request
[#17] src/flask/templating.py
  L200 stream_template_string(source: str, **context: t.Any) -> t.Iterator[str]
  L150 render_template_string(source: str, **context: t.Any) -> str
[#18] examples/tutorial/flaskr/auth.py
  L33 load_logged_in_user()
    calls: get_db, _AppCtxGlobals.get, Scaffold.get
[#19] examples/tutorial/flaskr/blog.py
  [bridge] L88 update(id)
    called by: create_app [examples/tutorial/flaskr/__init__.py], _prepare_send_file_kwargs, Config.from_mapping
```

## Pure 10k model response

```text
REASONING: The issue involves modifying the `flask.Config.from_file()` method to accept a file mode parameter. This change would allow users to load TOML files directly without needing to manually open the file in binary mode. The `Config.from_file()` method is defined in `flask/config.py`, which is the most relevant file for making this change.

FILES:
src/flask/config.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Add a file mode parameter to flask.Config.from_file()
Python 3.11 introduced native TOML support with the `tomllib` package. This could work nicely with the `flask.Config.from_file()` method as an easy way to load TOML config files:

```python
app.config.from_file("config.toml", tomllib.load)
```

However, `tomllib.load()` takes an object readable in binary mode, while `flask.Config.from_file()` opens a file in text mode, resulting in this error:

```
TypeError: File must be opened in binary mode, e.g. use `open('foo.toml', 'rb')`
```

We can get around this with a more verbose expression, like loading from a file opened with the built-in `open()` function and passing the `dict` to `app.Config.from_mapping()`:

```python
# We have to repeat the path joining that from_file() does
with open(os.path.join(app.config.root_path, "config.toml"), "rb") as file:
    app.config.from_mapping(tomllib.load(file))
```

But adding a file mode parameter to `flask.Config.from_file()` would enable the use of a simpler expression. E.g.:

```python
app.config.from_file("config.toml", tomllib.load, mode="b")
```


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
src/flask/config.py
  L232 Config.from_file(self, filename: str, load: t.Callable[[t.IO[t.Any]], t.Mapping], silent: bool=False) -> bool
    calls: load, Config.from_mapping
  L165 Config.from_pyfile(self, filename: str, silent: bool=False) -> bool
    calls: Config.from_object
    called by: Config.from_envvar, create_app [examples/tutorial/flaskr/__init__.py]
  L77 Config.from_envvar(self, variable_name: str, silent: bool=False) -> bool
    calls: Config.from_pyfile, _AppCtxGlobals.get, Scaffold.get
  L194 Config.from_object(self, obj: t.Union[object, str]) -> None
    called by: Config.from_pyfile
  L101 Config.from_prefixed_env(self, prefix: str='FLASK', *, loads: t.Callable[[str], t.Any]=json.loads) -> bool
    calls: loads
    called by: create_app [examples/celery/src/task_app/__init__.py]
  L275 Config.from_mapping(self, mapping: t.Optional[t.Mapping[str, t.Any]]=None, **kwargs: t.Any) -> bool
    called by: Config.from_file, create_app [examples/tutorial/flaskr/__init__.py], create_app [examples/celery/src/task_app/__init__.py]
  L294 Config.get_namespace(self, namespace: str, lowercase: bool=True, trim_namespace: bool=True) -> t.Dict[str, t.Any]
  L73 Config.__init__(self, root_path: str, defaults: t.Optional[dict]=None) -> None
src/flask/scaffold.py
  L333 Scaffold.open_resource(self, resource: str, mode: str='rb') -> t.IO[t.AnyStr]
  L278 Scaffold.get_send_file_max_age(self, filename: t.Optional[str]) -> t.Optional[int]
    called by: Scaffold.send_static_file
  L302 Scaffold.send_static_file(self, filename: str) -> 'Response'
    calls: send_from_directory, Scaffold.get_send_file_max_age
    called by: Flask.__init__
  L321 Scaffold.jinja_loader(self) -> t.Optional[FileSystemLoader]
  L532 Scaffold.before_request(self, f: T_before_request) -> T_before_request
    calls: _AppCtxGlobals.setdefault, SecureCookieSession.setdefault
  L815 _find_package_path(import_name)
    called by: find_package
  L76 Scaffold.__init__(self, import_name: str, static_folder: t.Optional[t.Union[str, os.PathLike]]=None, static_url_path: t.Optional[str]=None, template_folder: t.Optional[t.Union[str, os.PathLike]]=None, root_path: t.Optional[str]=None)
    calls: get_root_path
  L440 Scaffold.add_url_rule(self, rule: str, endpoint: t.Optional[str]=None, view_func: t.Optional[ft.RouteCallable]=None, provide_automatic_options: t.Optional[bool]=None, **options: t.Any) -> None
    called by: create_app [examples/tutorial/flaskr/__init__.py]
  L883 find_package(import_name: str)
    calls: _find_package_path
    called by: Flask.auto_find_instance_path
  L670 Scaffold.errorhandler(self, code_or_exception: t.Union[t.Type[Exception], int]) -> t.Callable[[T_error_handler], T_error_handler]
  L631 Scaffold.url_value_preprocessor(self, f: T_url_value_preprocessor) -> T_url_value_preprocessor
  L580 Scaffold.teardown_request(self, f: T_teardown) -> T_teardown
    calls: _AppCtxGlobals.setdefault, SecureCookieSession.setdefault
  [bridge] L368 Scaffold.get(self, rule: str, **options: t.Any) -> t.Callable[[T_route], T_route]
    called by: Flask.run, Config.from_envvar, get_root_path
src/flask/json/__init__.py
  L108 load(fp: t.IO[t.AnyStr], **kwargs: t.Any) -> t.Any
    calls: JSONProvider.load
    called by: Config.from_file, FlaskGroup._load_plugin_commands
  L47 dump(obj: t.Any, fp: t.IO[str], **kwargs: t.Any) -> None
    calls: JSONProvider.dump, _AppCtxGlobals.setdefault, SecureCookieSession.setdefault
  L138 jsonify(*args: t.Any, **kwargs: t.Any) -> Response
  L77 loads(s: str | bytes, **kwargs: t.Any) -> t.Any
    called by: Config.from_prefixed_env, SecureCookieSessionInterface.open_session
src/flask/app.py
  L648 Flask.open_instance_resource(self, resource: str, mode: str='rb') -> t.IO[t.AnyStr]
  L786 Flask.run(self, host: t.Optional[str]=None, port: t.Optional[int]=None, debug: t.Optional[bool]=None, load_dotenv: bool=True, **options: t.Any) -> None
    calls: load_dotenv, show_server_banner
    called by: celery_init_app
  L607 Flask.make_config(self, instance_relative: bool=False) -> Config
    calls: get_debug_flag
    called by: Flask.__init__
  L367 Flask.__init__(self, import_name: str, static_url_path: t.Optional[str]=None, static_folder: t.Optional[t.Union[str, os.PathLike]]='static', static_host: t.Optional[str]=None, host_matching: bool=False, subdomain_matching: bool=False, template_folder: t.Optional[t.Union[str, os.PathLike]]='templates', instance_path: t.Optional[str]=None, instance_relative_config: bool=False, root_path: t.Optional[str]=None)
    calls: Flask.make_config, Scaffold.send_static_file, Flask.auto_find_instance_path
  L767 Flask.debug(self) -> bool
  L535 Flask.name(self) -> str
  L635 Flask.auto_find_instance_path(self) -> str
    calls: find_package
    called by: Flask.__init__
  L660 Flask.create_jinja_environment(self) -> Environment
    calls: update
  L1871 Flask.create_url_adapter(self, request: t.Optional[Request]) -> t.Optional[MapAdapter]
    called by: Flask.url_for
  L1331 Flask.handle_user_exception(self, e: Exception) -> t.Union[HTTPException, ft.ResponseReturnValue]
    calls: Flask.trap_http_exception, Flask.ensure_sync
  L1296 Flask.trap_http_exception(self, e: Exception) -> bool
    called by: Flask.handle_user_exception
  L1363 Flask.handle_exception(self, e: Exception) -> Response
    calls: Flask.finalize_request, Flask.ensure_sync
    called by: Flask.wsgi_app
  L909 Flask.test_client(self, use_cookies: bool=True, **kwargs: t.Any) -> 'FlaskClient'
  L1570 Flask.async_to_sync(self, func: t.Callable[..., t.Coroutine]) -> t.Callable[..., t.Any]
    called by: Flask.ensure_sync
  L726 Flask.update_template_context(self, context: dict) -> None
    calls: update
  L2118 Flask.test_request_context(self, *args: t.Any, **kwargs: t.Any) -> RequestContext
    called by: FlaskClient.session_transaction
  L1504 Flask.finalize_request(self, rv: t.Union[ft.ResponseReturnValue, HTTPException], from_error_handler: bool=False) -> Response
    calls: Flask.make_response
    called by: Flask.handle_exception
  L1593 Flask.url_for(self, endpoint: str, *, _anchor: t.Optional[str]=None, _method: t.Optional[str]=None, _scheme: t.Optional[str]=None, _external: t.Optional[bool]=None, **values: t.Any) -> str
    calls: Flask.create_url_adapter, _AppCtxGlobals.get
    called by: url_for
  L552 Flask.logger(self) -> logging.Logger
  L1433 Flask.raise_routing_exception(self, request: Request) -> 'te.NoReturn'
  L2174 Flask.wsgi_app(self, environ: dict, start_response: t.Callable) -> t.Any
    calls: Flask.handle_exception, RequestContext.push, _AppCtxGlobals.get
  L1731 Flask.make_response(self, rv: ft.ResponseReturnValue) -> Response
    calls: update
    called by: Flask.finalize_request, make_response
  [bridge] L1556 Flask.ensure_sync(self, func: t.Callable) -> t.Callable
    calls: Flask.async_to_sync
    called by: Flask.handle_user_exception, Flask.handle_exception
src/flask/helpers.py
  L519 send_from_directory(directory: t.Union[os.PathLike, str], path: t.Union[os.PathLike, str], **kwargs: t.Any) -> 'Response'
    calls: _prepare_send_file_kwargs
    called by: Scaffold.send_static_file
  L391 send_file(path_or_file: t.Union[os.PathLike, str, t.BinaryIO], mimetype: t.Optional[str]=None, as_attachment: bool=False, download_name: t.Optional[str]=None, conditional: bool=True, etag: t.Union[bool, str]=True, last_modified: t.Optional[t.Union[datetime, int, float]]=None, max_age: t.Optional[t.Union[int, t.Callable[[t.Optional[str]], t.Optional[int]]]]=None) -> 'Response'
    calls: _prepare_send_file_kwargs
  L562 get_root_path(import_name: str) -> str
    calls: _AppCtxGlobals.get, Scaffold.get
    called by: Scaffold.__init__
  L378 _prepare_send_file_kwargs(**kwargs: t.Any) -> t.Dict[str, t.Any]
    calls: _AppCtxGlobals.get
    called by: send_from_directory, send_file
  L282 get_template_attribute(template_name: str, attribute: str) -> t.Any
  L51 stream_with_context(generator_or_function: t.Union[t.Iterator[t.AnyStr], t.Callable[..., t.Iterator[t.AnyStr]]]) -> t.Iterator[t.AnyStr]
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
  L130 make_response(*args: t.Any) -> 'Response'
    calls: Flask.make_response
  L304 flash(message: str, category: str='message') -> None
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
  L179 url_for(endpoint: str, *, _anchor: t.Optional[str]=None, _method: t.Optional[str]=None, _scheme: t.Optional[str]=None, _external: t.Optional[bool]=None, **values: t.Any) -> str
    calls: Flask.url_for
    called by: update
  [bridge] L28 get_debug_flag() -> bool
    called by: Flask.run, Flask.make_config, ScriptInfo.load_app
examples/tutorial/flaskr/__init__.py
  L6 create_app(test_config=None)
    calls: Config.from_pyfile, Config.from_mapping
    called by: ScriptInfo.load_app
src/flask/sessions.py
  L183 SessionInterface.get_cookie_domain(self, app: 'Flask') -> t.Optional[str]
    calls: SessionInterface.get_cookie_path
    called by: SecureCookieSessionInterface.save_session
  L241 SessionInterface.get_cookie_path(self, app: 'Flask') -> str
    called by: SessionInterface.get_cookie_domain, SecureCookieSessionInterface.save_session
  L297 SessionInterface.open_session(self, app: 'Flask', request: 'Request') -> t.Optional[SessionMixin]
    called by: FlaskClient.session_transaction, RequestContext.push
  L249 SessionInterface.get_cookie_httponly(self, app: 'Flask') -> bool
    called by: SecureCookieSessionInterface.save_session
  L281 SessionInterface.should_set_cookie(self, app: 'Flask', session: SessionMixin) -> bool
    called by: SecureCookieSessionInterface.save_session
  L179 SessionInterface.get_cookie_name(self, app: 'Flask') -> str
    called by: SecureCookieSessionInterface.save_session, SecureCookieSessionInterface.open_session
  L262 SessionInterface.get_cookie_samesite(self, app: 'Flask') -> str
    called by: SecureCookieSessionInterface.save_session
  L256 SessionInterface.get_cookie_secure(self, app: 'Flask') -> bool
    called by: SecureCookieSessionInterface.save_session
  L158 SessionInterface.make_null_session(self, app: 'Flask') -> NullSession
    called by: RequestContext.push
  [bridge] L82 SecureCookieSession.get(self, key: str, default: t.Any=None) -> t.Any
    called by: Flask.run, Config.from_envvar, get_root_path
  [bridge] L376 SecureCookieSessionInterface.save_session(self, app: 'Flask', session: SessionMixin, response: 'Response') -> None
    calls: SessionInterface.get_cookie_domain, SessionInterface.get_cookie_path
    called by: FlaskClient.session_transaction
  [bridge] L86 SecureCookieSession.setdefault(self, key: str, default: t.Any=None) -> t.Any
    called by: Flask.run, dump, Scaffold.before_request
  [bridge] L360 SecureCookieSessionInterface.open_session(self, app: 'Flask', request: 'Request') -> t.Optional[SecureCookieSession]
    calls: SessionInterface.get_cookie_name
    called by: FlaskClient.session_transaction
    overrides: SessionInterface.open_session
src/flask/cli.py
  L654 load_dotenv(path: str | os.PathLike | None=None) -> bool
    called by: Flask.run, _env_file_callback, FlaskGroup.make_context
  L446 _env_file_callback(ctx: click.Context, param: click.Option, value: str | None) -> str | None
    calls: load_dotenv
  L612 FlaskGroup.make_context(self, info_name: str | None, args: list[str], parent: click.Context | None=None, **extra: t.Any) -> click.Context
    calls: load_dotenv
  L941 shell_command() -> None
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
  L111 find_app_by_string(module, app_name)
  L636 FlaskGroup.parse_args(self, ctx: click.Context, args: list[str]) -> list[str]
  L292 ScriptInfo.load_app(self) -> Flask
    calls: create_app [examples/tutorial/flaskr/__init__.py], create_app [examples/celery/src/task_app/__init__.py]
    called by: FlaskGroup.get_command
  L510 FlaskGroup.__init__(self, add_default_commands: bool=True, create_app: t.Callable[..., Flask] | None=None, add_version_option: bool=True, load_dotenv: bool=True, set_debug_flag: bool=True, **extra: t.Any) -> None
    calls: _AppCtxGlobals.setdefault, SecureCookieSession.setdefault
  L547 FlaskGroup._load_plugin_commands(self)
    calls: load, JSONProvider.load
    called by: FlaskGroup.get_command
  L564 FlaskGroup.get_command(self, ctx, name)
    calls: ScriptInfo.load_app, FlaskGroup._load_plugin_commands
  L877 run_command(info, host, port, reload, debugger, with_threads, cert, extra_files, exclude_patterns)
    calls: ScriptInfo.load_app, show_server_banner, get_debug_flag
  L32 find_best_app(module)
  L591 FlaskGroup.list_commands(self, ctx)
    calls: ScriptInfo.load_app, FlaskGroup._load_plugin_commands, update
  L337 with_appcontext(f)
    calls: ScriptInfo.load_app
  L715 show_server_banner(debug, app_import_path)
    called by: Flask.run, run_command
  L740 CertParamType.convert(self, value, param, ctx)
  L187 prepare_import(path)
    called by: ScriptInfo.load_app
src/flask/json/provider.py
  L66 JSONProvider.load(self, fp: t.IO[t.AnyStr], **kwargs: t.Any) -> t.Any
    called by: load, FlaskGroup._load_plugin_commands
  L48 JSONProvider.dump(self, obj: t.Any, fp: t.IO[str], **kwargs: t.Any) -> None
    called by: dump
src/flask/debughelpers.py
  L19 DebugFilesKeyError.__init__(self, request, key)
src/flask/wrappers.py
  L111 Request._load_form_data(self) -> None
  L161 Response.max_cookie_size(self) -> int
  L53 Request.max_content_length(self) -> t.Optional[int]
examples/celery/src/task_app/__init__.py
  L7 create_app() -> Flask
    calls: Config.from_prefixed_env, Config.from_mapping
    called by: ScriptInfo.load_app
  L29 celery_init_app(app: Flask) -> Celery
    calls: Flask.run
    called by: create_app [examples/celery/src/task_app/__init__.py]
src/flask/testing.py
  L121 FlaskClient.session_transaction(self, *args: t.Any, **kwargs: t.Any) -> t.Generator[SessionMixin, None, None]
    calls: SessionInterface.open_session, Flask.test_request_context, _AppCtxGlobals.get
  L85 EnvironBuilder.json_dumps(self, obj: t.Any, **kwargs: t.Any) -> str
  L45 EnvironBuilder.__init__(self, app: 'Flask', path: str='/', base_url: t.Optional[str]=None, subdomain: t.Optional[str]=None, url_scheme: t.Optional[str]=None, *args: t.Any, **kwargs: t.Any) -> None
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
src/flask/logging.py
  L14 wsgi_errors_stream() -> t.TextIO
examples/tutorial/flaskr/db.py
  L8 get_db()
    called by: load_logged_in_user, update
src/flask/ctx.py
  L356 RequestContext.push(self) -> None
    calls: SessionInterface.open_session, SessionInterface.make_null_session
    called by: Flask.wsgi_app
  L146 copy_current_request_context(f: t.Callable) -> t.Callable
    calls: _AppCtxGlobals.get, Scaffold.get, SecureCookieSession.get
  [bridge] L63 _AppCtxGlobals.get(self, name: str, default: t.Optional[t.Any]=None) -> t.Any
    called by: Flask.run, Config.from_envvar, get_root_path
  [bridge] L88 _AppCtxGlobals.setdefault(self, name: str, default: t.Any=None) -> t.Any
    called by: Flask.run, dump, Scaffold.before_request
src/flask/templating.py
  L200 stream_template_string(source: str, **context: t.Any) -> t.Iterator[str]
  L150 render_template_string(source: str, **context: t.Any) -> str
examples/tutorial/flaskr/auth.py
  L33 load_logged_in_user()
    calls: get_db, _AppCtxGlobals.get, Scaffold.get
examples/tutorial/flaskr/blog.py
  [bridge] L88 update(id)
    called by: create_app [examples/tutorial/flaskr/__init__.py], _prepare_send_file_kwargs, Config.from_mapping
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
