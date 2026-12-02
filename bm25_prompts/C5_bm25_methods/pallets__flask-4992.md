# pallets__flask-4992 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `src/flask/config.py` |
| Gold in BM25 view | ✅ #1 of 18 files |
| View tokens | 2551 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `src/flask/config.py` |
| SWE-agent `none` | ✅ | submitted | 10 | `src/flask/config.py` |
| SWE-agent `mask` | ✅ | submitted | 10 | `src/flask/config.py` |
| SWE-agent `custom` | ✅ | submitted | 11 | `src/flask/config.py` |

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

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] src/flask/config.py  ◀ GOLD
  L232 Config.from_file(self, filename: str, load: t.Callable[[t.IO[t.Any]], t.Mapping], silent: bool=False) -> bool  ◀ GOLD
  L165 Config.from_pyfile(self, filename: str, silent: bool=False) -> bool  ◀ GOLD
  L77 Config.from_envvar(self, variable_name: str, silent: bool=False) -> bool  ◀ GOLD
  L194 Config.from_object(self, obj: t.Union[object, str]) -> None  ◀ GOLD
  L101 Config.from_prefixed_env(self, prefix: str='FLASK', *, loads: t.Callable[[str], t.Any]=json.loads) -> bool  ◀ GOLD
  L275 Config.from_mapping(self, mapping: t.Optional[t.Mapping[str, t.Any]]=None, **kwargs: t.Any) -> bool  ◀ GOLD
  L294 Config.get_namespace(self, namespace: str, lowercase: bool=True, trim_namespace: bool=True) -> t.Dict[str, t.Any]  ◀ GOLD
  L73 Config.__init__(self, root_path: str, defaults: t.Optional[dict]=None) -> None  ◀ GOLD
[#2] src/flask/scaffold.py
  L333 Scaffold.open_resource(self, resource: str, mode: str='rb') -> t.IO[t.AnyStr]
  L278 Scaffold.get_send_file_max_age(self, filename: t.Optional[str]) -> t.Optional[int]
  L302 Scaffold.send_static_file(self, filename: str) -> 'Response'
  L321 Scaffold.jinja_loader(self) -> t.Optional[FileSystemLoader]
  L532 Scaffold.before_request(self, f: T_before_request) -> T_before_request
  L815 _find_package_path(import_name)
  L76 Scaffold.__init__(self, import_name: str, static_folder: t.Optional[t.Union[str, os.PathLike]]=None, static_url_path: t.Optional[str]=None, template_folder: t.Optional[t.Union[str, os.PathLike]]=None, root_path: t.Optional[str]=None)
  L440 Scaffold.add_url_rule(self, rule: str, endpoint: t.Optional[str]=None, view_func: t.Optional[ft.RouteCallable]=None, provide_automatic_options: t.Optional[bool]=None, **options: t.Any) -> None
  L883 find_package(import_name: str)
  L670 Scaffold.errorhandler(self, code_or_exception: t.Union[t.Type[Exception], int]) -> t.Callable[[T_error_handler], T_error_handler]
  L631 Scaffold.url_value_preprocessor(self, f: T_url_value_preprocessor) -> T_url_value_preprocessor
  L580 Scaffold.teardown_request(self, f: T_teardown) -> T_teardown
[#3] src/flask/json/__init__.py
  L108 load(fp: t.IO[t.AnyStr], **kwargs: t.Any) -> t.Any
  L47 dump(obj: t.Any, fp: t.IO[str], **kwargs: t.Any) -> None
  L138 jsonify(*args: t.Any, **kwargs: t.Any) -> Response
  L77 loads(s: str | bytes, **kwargs: t.Any) -> t.Any
[#4] src/flask/app.py
  L648 Flask.open_instance_resource(self, resource: str, mode: str='rb') -> t.IO[t.AnyStr]
  L786 Flask.run(self, host: t.Optional[str]=None, port: t.Optional[int]=None, debug: t.Optional[bool]=None, load_dotenv: bool=True, **options: t.Any) -> None
  L607 Flask.make_config(self, instance_relative: bool=False) -> Config
  L367 Flask.__init__(self, import_name: str, static_url_path: t.Optional[str]=None, static_folder: t.Optional[t.Union[str, os.PathLike]]='static', static_host: t.Optional[str]=None, host_matching: bool=False, subdomain_matching: bool=False, template_folder: t.Optional[t.Union[str, os.PathLike]]='templates', instance_path: t.Optional[str]=None, instance_relative_config: bool=False, root_path: t.Optional[str]=None)
  L767 Flask.debug(self) -> bool
  L535 Flask.name(self) -> str
  L635 Flask.auto_find_instance_path(self) -> str
  L660 Flask.create_jinja_environment(self) -> Environment
  L1871 Flask.create_url_adapter(self, request: t.Optional[Request]) -> t.Optional[MapAdapter]
  L1331 Flask.handle_user_exception(self, e: Exception) -> t.Union[HTTPException, ft.ResponseReturnValue]
  L1296 Flask.trap_http_exception(self, e: Exception) -> bool
  L1363 Flask.handle_exception(self, e: Exception) -> Response
  L909 Flask.test_client(self, use_cookies: bool=True, **kwargs: t.Any) -> 'FlaskClient'
  L1570 Flask.async_to_sync(self, func: t.Callable[..., t.Coroutine]) -> t.Callable[..., t.Any]
  L726 Flask.update_template_context(self, context: dict) -> None
  L2118 Flask.test_request_context(self, *args: t.Any, **kwargs: t.Any) -> RequestContext
  L1504 Flask.finalize_request(self, rv: t.Union[ft.ResponseReturnValue, HTTPException], from_error_handler: bool=False) -> Response
  L1593 Flask.url_for(self, endpoint: str, *, _anchor: t.Optional[str]=None, _method: t.Optional[str]=None, _scheme: t.Optional[str]=None, _external: t.Optional[bool]=None, **values: t.Any) -> str
  L552 Flask.logger(self) -> logging.Logger
  L1433 Flask.raise_routing_exception(self, request: Request) -> 'te.NoReturn'
  L2174 Flask.wsgi_app(self, environ: dict, start_response: t.Callable) -> t.Any
  L1731 Flask.make_response(self, rv: ft.ResponseReturnValue) -> Response
[#5] src/flask/helpers.py
  L519 send_from_directory(directory: t.Union[os.PathLike, str], path: t.Union[os.PathLike, str], **kwargs: t.Any) -> 'Response'
  L391 send_file(path_or_file: t.Union[os.PathLike, str, t.BinaryIO], mimetype: t.Optional[str]=None, as_attachment: bool=False, download_name: t.Optional[str]=None, conditional: bool=True, etag: t.Union[bool, str]=True, last_modified: t.Optional[t.Union[datetime, int, float]]=None, max_age: t.Optional[t.Union[int, t.Callable[[t.Optional[str]], t.Optional[int]]]]=None) -> 'Response'
  L562 get_root_path(import_name: str) -> str
  L378 _prepare_send_file_kwargs(**kwargs: t.Any) -> t.Dict[str, t.Any]
  L282 get_template_attribute(template_name: str, attribute: str) -> t.Any
  L51 stream_with_context(generator_or_function: t.Union[t.Iterator[t.AnyStr], t.Callable[..., t.Iterator[t.AnyStr]]]) -> t.Iterator[t.AnyStr]
  L130 make_response(*args: t.Any) -> 'Response'
  L304 flash(message: str, category: str='message') -> None
  L179 url_for(endpoint: str, *, _anchor: t.Optional[str]=None, _method: t.Optional[str]=None, _scheme: t.Optional[str]=None, _external: t.Optional[bool]=None, **values: t.Any) -> str
[#6] examples/tutorial/flaskr/__init__.py
  L6 create_app(test_config=None)
[#7] src/flask/sessions.py
  L183 SessionInterface.get_cookie_domain(self, app: 'Flask') -> t.Optional[str]
  L241 SessionInterface.get_cookie_path(self, app: 'Flask') -> str
  L297 SessionInterface.open_session(self, app: 'Flask', request: 'Request') -> t.Optional[SessionMixin]
  L249 SessionInterface.get_cookie_httponly(self, app: 'Flask') -> bool
  L281 SessionInterface.should_set_cookie(self, app: 'Flask', session: SessionMixin) -> bool
  L179 SessionInterface.get_cookie_name(self, app: 'Flask') -> str
  L262 SessionInterface.get_cookie_samesite(self, app: 'Flask') -> str
  L256 SessionInterface.get_cookie_secure(self, app: 'Flask') -> bool
  L158 SessionInterface.make_null_session(self, app: 'Flask') -> NullSession
[#8] src/flask/cli.py
  L654 load_dotenv(path: str | os.PathLike | None=None) -> bool
  L446 _env_file_callback(ctx: click.Context, param: click.Option, value: str | None) -> str | None
  L612 FlaskGroup.make_context(self, info_name: str | None, args: list[str], parent: click.Context | None=None, **extra: t.Any) -> click.Context
  L941 shell_command() -> None
  L111 find_app_by_string(module, app_name)
  L636 FlaskGroup.parse_args(self, ctx: click.Context, args: list[str]) -> list[str]
  L292 ScriptInfo.load_app(self) -> Flask
  L510 FlaskGroup.__init__(self, add_default_commands: bool=True, create_app: t.Callable[..., Flask] | None=None, add_version_option: bool=True, load_dotenv: bool=True, set_debug_flag: bool=True, **extra: t.Any) -> None
  L547 FlaskGroup._load_plugin_commands(self)
  L564 FlaskGroup.get_command(self, ctx, name)
  L877 run_command(info, host, port, reload, debugger, with_threads, cert, extra_files, exclude_patterns)
  L32 find_best_app(module)
  L591 FlaskGroup.list_commands(self, ctx)
  L337 with_appcontext(f)
  L715 show_server_banner(debug, app_import_path)
  L740 CertParamType.convert(self, value, param, ctx)
  L187 prepare_import(path)
[#9] src/flask/json/provider.py
  L66 JSONProvider.load(self, fp: t.IO[t.AnyStr], **kwargs: t.Any) -> t.Any
  L48 JSONProvider.dump(self, obj: t.Any, fp: t.IO[str], **kwargs: t.Any) -> None
[#10] src/flask/debughelpers.py
  L19 DebugFilesKeyError.__init__(self, request, key)
[#11] src/flask/wrappers.py
  L111 Request._load_form_data(self) -> None
  L161 Response.max_cookie_size(self) -> int
  L53 Request.max_content_length(self) -> t.Optional[int]
[#12] examples/celery/src/task_app/__init__.py
  L7 create_app() -> Flask
  L29 celery_init_app(app: Flask) -> Celery
[#13] src/flask/testing.py
  L121 FlaskClient.session_transaction(self, *args: t.Any, **kwargs: t.Any) -> t.Generator[SessionMixin, None, None]
  L85 EnvironBuilder.json_dumps(self, obj: t.Any, **kwargs: t.Any) -> str
  L45 EnvironBuilder.__init__(self, app: 'Flask', path: str='/', base_url: t.Optional[str]=None, subdomain: t.Optional[str]=None, url_scheme: t.Optional[str]=None, *args: t.Any, **kwargs: t.Any) -> None
[#14] src/flask/logging.py
  L14 wsgi_errors_stream() -> t.TextIO
[#15] examples/tutorial/flaskr/db.py
  L8 get_db()
[#16] src/flask/ctx.py
  L356 RequestContext.push(self) -> None
  L146 copy_current_request_context(f: t.Callable) -> t.Callable
[#17] src/flask/templating.py
  L200 stream_template_string(source: str, **context: t.Any) -> t.Iterator[str]
  L150 render_template_string(source: str, **context: t.Any) -> str
[#18] examples/tutorial/flaskr/auth.py
  L33 load_logged_in_user()
```

## Pure 10k model response

```text
REASONING: The issue involves modifying the `flask.Config.from_file()` method to accept a file mode parameter. This change would allow users to specify whether the file should be opened in binary or text mode when loading configuration files. The relevant part of the code is in the `Config` class within the `flask/config.py` file.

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
  L165 Config.from_pyfile(self, filename: str, silent: bool=False) -> bool
  L77 Config.from_envvar(self, variable_name: str, silent: bool=False) -> bool
  L194 Config.from_object(self, obj: t.Union[object, str]) -> None
  L101 Config.from_prefixed_env(self, prefix: str='FLASK', *, loads: t.Callable[[str], t.Any]=json.loads) -> bool
  L275 Config.from_mapping(self, mapping: t.Optional[t.Mapping[str, t.Any]]=None, **kwargs: t.Any) -> bool
  L294 Config.get_namespace(self, namespace: str, lowercase: bool=True, trim_namespace: bool=True) -> t.Dict[str, t.Any]
  L73 Config.__init__(self, root_path: str, defaults: t.Optional[dict]=None) -> None
src/flask/scaffold.py
  L333 Scaffold.open_resource(self, resource: str, mode: str='rb') -> t.IO[t.AnyStr]
  L278 Scaffold.get_send_file_max_age(self, filename: t.Optional[str]) -> t.Optional[int]
  L302 Scaffold.send_static_file(self, filename: str) -> 'Response'
  L321 Scaffold.jinja_loader(self) -> t.Optional[FileSystemLoader]
  L532 Scaffold.before_request(self, f: T_before_request) -> T_before_request
  L815 _find_package_path(import_name)
  L76 Scaffold.__init__(self, import_name: str, static_folder: t.Optional[t.Union[str, os.PathLike]]=None, static_url_path: t.Optional[str]=None, template_folder: t.Optional[t.Union[str, os.PathLike]]=None, root_path: t.Optional[str]=None)
  L440 Scaffold.add_url_rule(self, rule: str, endpoint: t.Optional[str]=None, view_func: t.Optional[ft.RouteCallable]=None, provide_automatic_options: t.Optional[bool]=None, **options: t.Any) -> None
  L883 find_package(import_name: str)
  L670 Scaffold.errorhandler(self, code_or_exception: t.Union[t.Type[Exception], int]) -> t.Callable[[T_error_handler], T_error_handler]
  L631 Scaffold.url_value_preprocessor(self, f: T_url_value_preprocessor) -> T_url_value_preprocessor
  L580 Scaffold.teardown_request(self, f: T_teardown) -> T_teardown
src/flask/json/__init__.py
  L108 load(fp: t.IO[t.AnyStr], **kwargs: t.Any) -> t.Any
  L47 dump(obj: t.Any, fp: t.IO[str], **kwargs: t.Any) -> None
  L138 jsonify(*args: t.Any, **kwargs: t.Any) -> Response
  L77 loads(s: str | bytes, **kwargs: t.Any) -> t.Any
src/flask/app.py
  L648 Flask.open_instance_resource(self, resource: str, mode: str='rb') -> t.IO[t.AnyStr]
  L786 Flask.run(self, host: t.Optional[str]=None, port: t.Optional[int]=None, debug: t.Optional[bool]=None, load_dotenv: bool=True, **options: t.Any) -> None
  L607 Flask.make_config(self, instance_relative: bool=False) -> Config
  L367 Flask.__init__(self, import_name: str, static_url_path: t.Optional[str]=None, static_folder: t.Optional[t.Union[str, os.PathLike]]='static', static_host: t.Optional[str]=None, host_matching: bool=False, subdomain_matching: bool=False, template_folder: t.Optional[t.Union[str, os.PathLike]]='templates', instance_path: t.Optional[str]=None, instance_relative_config: bool=False, root_path: t.Optional[str]=None)
  L767 Flask.debug(self) -> bool
  L535 Flask.name(self) -> str
  L635 Flask.auto_find_instance_path(self) -> str
  L660 Flask.create_jinja_environment(self) -> Environment
  L1871 Flask.create_url_adapter(self, request: t.Optional[Request]) -> t.Optional[MapAdapter]
  L1331 Flask.handle_user_exception(self, e: Exception) -> t.Union[HTTPException, ft.ResponseReturnValue]
  L1296 Flask.trap_http_exception(self, e: Exception) -> bool
  L1363 Flask.handle_exception(self, e: Exception) -> Response
  L909 Flask.test_client(self, use_cookies: bool=True, **kwargs: t.Any) -> 'FlaskClient'
  L1570 Flask.async_to_sync(self, func: t.Callable[..., t.Coroutine]) -> t.Callable[..., t.Any]
  L726 Flask.update_template_context(self, context: dict) -> None
  L2118 Flask.test_request_context(self, *args: t.Any, **kwargs: t.Any) -> RequestContext
  L1504 Flask.finalize_request(self, rv: t.Union[ft.ResponseReturnValue, HTTPException], from_error_handler: bool=False) -> Response
  L1593 Flask.url_for(self, endpoint: str, *, _anchor: t.Optional[str]=None, _method: t.Optional[str]=None, _scheme: t.Optional[str]=None, _external: t.Optional[bool]=None, **values: t.Any) -> str
  L552 Flask.logger(self) -> logging.Logger
  L1433 Flask.raise_routing_exception(self, request: Request) -> 'te.NoReturn'
  L2174 Flask.wsgi_app(self, environ: dict, start_response: t.Callable) -> t.Any
  L1731 Flask.make_response(self, rv: ft.ResponseReturnValue) -> Response
src/flask/helpers.py
  L519 send_from_directory(directory: t.Union[os.PathLike, str], path: t.Union[os.PathLike, str], **kwargs: t.Any) -> 'Response'
  L391 send_file(path_or_file: t.Union[os.PathLike, str, t.BinaryIO], mimetype: t.Optional[str]=None, as_attachment: bool=False, download_name: t.Optional[str]=None, conditional: bool=True, etag: t.Union[bool, str]=True, last_modified: t.Optional[t.Union[datetime, int, float]]=None, max_age: t.Optional[t.Union[int, t.Callable[[t.Optional[str]], t.Optional[int]]]]=None) -> 'Response'
  L562 get_root_path(import_name: str) -> str
  L378 _prepare_send_file_kwargs(**kwargs: t.Any) -> t.Dict[str, t.Any]
  L282 get_template_attribute(template_name: str, attribute: str) -> t.Any
  L51 stream_with_context(generator_or_function: t.Union[t.Iterator[t.AnyStr], t.Callable[..., t.Iterator[t.AnyStr]]]) -> t.Iterator[t.AnyStr]
  L130 make_response(*args: t.Any) -> 'Response'
  L304 flash(message: str, category: str='message') -> None
  L179 url_for(endpoint: str, *, _anchor: t.Optional[str]=None, _method: t.Optional[str]=None, _scheme: t.Optional[str]=None, _external: t.Optional[bool]=None, **values: t.Any) -> str
examples/tutorial/flaskr/__init__.py
  L6 create_app(test_config=None)
src/flask/sessions.py
  L183 SessionInterface.get_cookie_domain(self, app: 'Flask') -> t.Optional[str]
  L241 SessionInterface.get_cookie_path(self, app: 'Flask') -> str
  L297 SessionInterface.open_session(self, app: 'Flask', request: 'Request') -> t.Optional[SessionMixin]
  L249 SessionInterface.get_cookie_httponly(self, app: 'Flask') -> bool
  L281 SessionInterface.should_set_cookie(self, app: 'Flask', session: SessionMixin) -> bool
  L179 SessionInterface.get_cookie_name(self, app: 'Flask') -> str
  L262 SessionInterface.get_cookie_samesite(self, app: 'Flask') -> str
  L256 SessionInterface.get_cookie_secure(self, app: 'Flask') -> bool
  L158 SessionInterface.make_null_session(self, app: 'Flask') -> NullSession
src/flask/cli.py
  L654 load_dotenv(path: str | os.PathLike | None=None) -> bool
  L446 _env_file_callback(ctx: click.Context, param: click.Option, value: str | None) -> str | None
  L612 FlaskGroup.make_context(self, info_name: str | None, args: list[str], parent: click.Context | None=None, **extra: t.Any) -> click.Context
  L941 shell_command() -> None
  L111 find_app_by_string(module, app_name)
  L636 FlaskGroup.parse_args(self, ctx: click.Context, args: list[str]) -> list[str]
  L292 ScriptInfo.load_app(self) -> Flask
  L510 FlaskGroup.__init__(self, add_default_commands: bool=True, create_app: t.Callable[..., Flask] | None=None, add_version_option: bool=True, load_dotenv: bool=True, set_debug_flag: bool=True, **extra: t.Any) -> None
  L547 FlaskGroup._load_plugin_commands(self)
  L564 FlaskGroup.get_command(self, ctx, name)
  L877 run_command(info, host, port, reload, debugger, with_threads, cert, extra_files, exclude_patterns)
  L32 find_best_app(module)
  L591 FlaskGroup.list_commands(self, ctx)
  L337 with_appcontext(f)
  L715 show_server_banner(debug, app_import_path)
  L740 CertParamType.convert(self, value, param, ctx)
  L187 prepare_import(path)
src/flask/json/provider.py
  L66 JSONProvider.load(self, fp: t.IO[t.AnyStr], **kwargs: t.Any) -> t.Any
  L48 JSONProvider.dump(self, obj: t.Any, fp: t.IO[str], **kwargs: t.Any) -> None
src/flask/debughelpers.py
  L19 DebugFilesKeyError.__init__(self, request, key)
src/flask/wrappers.py
  L111 Request._load_form_data(self) -> None
  L161 Response.max_cookie_size(self) -> int
  L53 Request.max_content_length(self) -> t.Optional[int]
examples/celery/src/task_app/__init__.py
  L7 create_app() -> Flask
  L29 celery_init_app(app: Flask) -> Celery
src/flask/testing.py
  L121 FlaskClient.session_transaction(self, *args: t.Any, **kwargs: t.Any) -> t.Generator[SessionMixin, None, None]
  L85 EnvironBuilder.json_dumps(self, obj: t.Any, **kwargs: t.Any) -> str
  L45 EnvironBuilder.__init__(self, app: 'Flask', path: str='/', base_url: t.Optional[str]=None, subdomain: t.Optional[str]=None, url_scheme: t.Optional[str]=None, *args: t.Any, **kwargs: t.Any) -> None
src/flask/logging.py
  L14 wsgi_errors_stream() -> t.TextIO
examples/tutorial/flaskr/db.py
  L8 get_db()
src/flask/ctx.py
  L356 RequestContext.push(self) -> None
  L146 copy_current_request_context(f: t.Callable) -> t.Callable
src/flask/templating.py
  L200 stream_template_string(source: str, **context: t.Any) -> t.Iterator[str]
  L150 render_template_string(source: str, **context: t.Any) -> str
examples/tutorial/flaskr/auth.py
  L33 load_logged_in_user()
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
