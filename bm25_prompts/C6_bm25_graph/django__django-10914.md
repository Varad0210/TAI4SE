# django__django-10914 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `django/conf/global_settings.py` |
| Gold in BM25 view | ❌ **not in view** |
| View tokens | 3025 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `django/core/files/uploadedfile.py`, `django/core/files/uploadhandler.py`, `django/core/files/storage.py` (+7) |
| SWE-agent `none` | ❌ | context_overflow | 27 | — |
| SWE-agent `mask` | ❌ | submitted | 13 | `django/core/files/uploadedfile.py` |
| SWE-agent `custom` | ❌ | submitted | 16 | `django/core/files/uploadedfile.py` |

## Issue

```text
Set default FILE_UPLOAD_PERMISSION to 0o644.
Description
	
Hello,
As far as I can see, the ​File Uploads documentation page does not mention any permission issues.
What I would like to see is a warning that in absence of explicitly configured FILE_UPLOAD_PERMISSIONS, the permissions for a file uploaded to FileSystemStorage might not be consistent depending on whether a MemoryUploadedFile or a TemporaryUploadedFile was used for temporary storage of the uploaded data (which, with the default FILE_UPLOAD_HANDLERS, in turn depends on the uploaded data size).
The tempfile.NamedTemporaryFile + os.rename sequence causes the resulting file permissions to be 0o0600 on some systems (I experience it here on CentOS 7.4.1708 and Python 3.6.5). In all probability, the implementation of Python's built-in tempfile module explicitly sets such permissions for temporary files due to security considerations.
I found mentions of this issue ​on GitHub, but did not manage to find any existing bug report in Django's bug tracker.

```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] django/core/files/uploadedfile.py
  L59 TemporaryUploadedFile.__init__(self, name, content_type, size, charset, content_type_extra=None)
  L68 TemporaryUploadedFile.close(self)
  L64 TemporaryUploadedFile.temporary_file_path(self)
    called by: FileSystemStorage._save, ImageField.to_python
  L38 UploadedFile._set_name(self, name)
  L90 InMemoryUploadedFile.chunks(self, chunk_size=None)
    called by: FileSystemStorage._save, HashedFilesMixin.file_hash
  L108 SimpleUploadedFile.from_dict(cls, file_dict)
  L86 InMemoryUploadedFile.open(self, mode=None)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
  L94 InMemoryUploadedFile.multiple_chunks(self, chunk_size=None)
  L82 InMemoryUploadedFile.__init__(self, file, field_name, name, content_type, size, charset, content_type_extra=None)
  L25 UploadedFile.__init__(self, file=None, name=None, content_type=None, size=None, charset=None, content_type_extra=None)
  L35 UploadedFile._get_name(self)
[#2] django/core/files/uploadhandler.py
  L135 TemporaryFileUploadHandler.new_file(self, *args, **kwargs)
    calls: FileUploadHandler.new_file
    called by: MultiPartParser.parse
    overrides: FileUploadHandler.new_file
  L114 FileUploadHandler.file_complete(self, file_size)
    called by: MultiPartParser.handle_file_complete
  L178 MemoryFileUploadHandler.file_complete(self, file_size)
    called by: MultiPartParser.handle_file_complete
    overrides: FileUploadHandler.file_complete
  L145 TemporaryFileUploadHandler.file_complete(self, file_size)
    called by: MultiPartParser.handle_file_complete
    overrides: FileUploadHandler.file_complete
  L195 load_handler(path, *args, **kwargs)
    called by: HttpRequest._initialize_handlers
  L156 MemoryFileUploadHandler.handle_raw_input(self, input_data, META, content_length, boundary, encoding=None)
    called by: MultiPartParser.parse
  L107 FileUploadHandler.receive_data_chunk(self, raw_data, start)
    called by: MultiPartParser.parse
  L142 TemporaryFileUploadHandler.receive_data_chunk(self, raw_data, start)
    calls: WKTWriter.write
    called by: MultiPartParser.parse
    overrides: FileUploadHandler.receive_data_chunk
  L171 MemoryFileUploadHandler.receive_data_chunk(self, raw_data, start)
    calls: WKTWriter.write
    called by: MultiPartParser.parse
    overrides: FileUploadHandler.receive_data_chunk
  L93 FileUploadHandler.new_file(self, field_name, file_name, content_type, content_length, charset=None, content_type_extra=None)
    called by: TemporaryFileUploadHandler.new_file, MultiPartParser.parse, MemoryFileUploadHandler.new_file
  L165 MemoryFileUploadHandler.new_file(self, *args, **kwargs)
    calls: TemporaryFileUploadHandler.new_file
    called by: TemporaryFileUploadHandler.new_file, MultiPartParser.parse
[#3] django/core/files/storage.py
  L226 FileSystemStorage._save(self, name, content)
    calls: TemporaryUploadedFile.temporary_file_path, file_move_safe, Storage.get_available_name
  L216 FileSystemStorage.file_permissions_mode(self)
  L220 FileSystemStorage.directory_permissions_mode(self)
  L186 FileSystemStorage._clear_cached_properties(self, setting, **kwargs)
  L63 Storage.get_available_name(self, name, max_length=None)
    calls: Storage.exists
    called by: FileSystemStorage._save, Storage.save
  L289 FileSystemStorage.delete(self, name)
  L178 FileSystemStorage.__init__(self, location=None, base_url=None, file_permissions_mode=None, directory_permissions_mode=None)
  L38 Storage.save(self, name, content, max_length=None)
    calls: FileSystemStorage._save, Storage.get_available_name
  L103 Storage.path(self, name)
    called by: Command.delete_file, Command.link_file, Command.copy_file
  L94 Storage.generate_filename(self, filename)
    calls: Query.join, join
    called by: FileField.generate_filename
  L120 Storage.exists(self, name)
    called by: Storage.get_available_name, Command.delete_file, HashedFilesMixin._post_process
  L319 FileSystemStorage.size(self, name)
[#4] django/contrib/sessions/backends/file.py
  L111 SessionStore.save(self, must_create=False)
    calls: InMemoryUploadedFile.open, SessionStore._key_to_file, WKTWriter.write
  L26 SessionStore._get_storage_path(cls)
    called by: SessionStore.clear_expired
  L75 SessionStore.load(self)
    calls: SessionStore._key_to_file
    called by: SessionStore.clear_expired
  L41 SessionStore._key_to_file(self, session_key=None)
    calls: Query.join
    called by: SessionStore.save, SessionStore.load
  L189 SessionStore.clear_expired(cls)
    calls: SessionStore._get_storage_path, SessionStore.load
[#5] django/core/files/move.py
  L30 file_move_safe(old_file_name, new_file_name, chunk_size=1024 * 64, allow_overwrite=False)
    calls: InMemoryUploadedFile.open
    called by: FileSystemStorage._save, FileBasedCache.set
[#6] django/forms/fields.py
  L605 ImageField.to_python(self, data)
    calls: TemporaryUploadedFile.temporary_file_path, InMemoryUploadedFile.open
    overrides: FileField.to_python
  L547 FileField.to_python(self, data)
  L153 Field.bound_data(self, data, initial)
  L568 FileField.clean(self, data, initial=None)
[#7] django/db/models/fields/files.py
  L150 FileDescriptor.__get__(self, instance, cls=None)
  L295 FileField.generate_filename(self, instance, filename)
    calls: Storage.generate_filename, Query.join, join
  L223 FileField.__init__(self, verbose_name=None, name=None, upload_to='', storage=None, **kwargs)
  L125 FieldFile.__getstate__(self)
  L332 ImageFileDescriptor.__set__(self, instance, value)
    calls: ImageField.update_dimension_fields
  L405 ImageField.update_dimension_fields(self, instance, force=False, *args, **kwargs)
    called by: ImageFileDescriptor.__set__
  L265 FileField.deconstruct(self)
  L284 FileField.pre_save(self, model_instance, add)
  L251 FileField._check_upload_to(self)
[#8] django/http/multipartparser.py
  L100 MultiPartParser.parse(self)
    calls: TemporaryFileUploadHandler.new_file, MultiPartParser._close_files, MultiPartParser.handle_file_complete
  L300 MultiPartParser._close_files(self)
    called by: MultiPartParser.parse
  L285 MultiPartParser.handle_file_complete(self, old_field_name, counters)
    calls: FileUploadHandler.file_complete, MemoryFileUploadHandler.file_complete
    called by: MultiPartParser.parse
  L49 MultiPartParser.__init__(self, META, input_data, upload_handlers, encoding=None)
[#9] django/utils/archive.py
  L101 BaseArchive._copy_permissions(mode, filename)
[#10] django/forms/widgets.py
  L428 ClearableFileInput.value_from_datadict(self, data, files, name)
[#11] django/core/files/images.py
  L33 get_image_dimensions(file_or_path, close=False)
[#12] django/test/client.py
  L228 encode_file(boundary, key, file)
    called by: encode_multipart
  L174 encode_multipart(boundary, data)
    calls: encode_file, Query.join, join
  [bridge] L77 FakePayload.write(self, content)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
[#13] django/contrib/staticfiles/management/commands/collectstatic.py
  L244 Command.delete_file(self, path, prefixed_path, source_storage)
    calls: Storage.path
    called by: Command.link_file, Command.copy_file
  L294 Command.link_file(self, path, prefixed_path, source_storage)
    calls: Command.delete_file, Storage.path
  L330 Command.copy_file(self, path, prefixed_path, source_storage)
    calls: Command.delete_file, InMemoryUploadedFile.open, Storage.path
  L85 Command.collect(self)
    calls: Query.join, join, WKTWriter.write
[#14] django/utils/encoding.py
  L236 filepath_to_uri(path)
[#15] django/core/management/commands/makemessages.py
  L497 Command.process_locale_dir(self, locale_dir, files)
    calls: BuildFile.cleanup, Query.join, join
  L450 Command.find_files(self, root)
    calls: Query.join, join, WKTWriter.write
  L143 BuildFile.cleanup(self)
    calls: Storage.exists
    called by: Command.process_locale_dir
[#16] django/core/mail/backends/filebased.py
  L14 EmailBackend.__init__(self, *args, file_path=None, **kwargs)
[#17] django/http/request.py
  L265 HttpRequest.parse_file_upload(self, META, post_data)
    calls: MultiPartParser.parse
  L248 HttpRequest._initialize_handlers(self)
    calls: load_handler
[#18] django/core/management/commands/compilemessages.py
  L117 Command.compile_messages(self, locations)
    calls: Query.join, join, WKTWriter.write
[#19] django/utils/autoreload.py
  L184 get_child_arguments()
  L96 iter_all_python_module_files()
  L326 StatReloader.loop_files(self, previous_times, previous_timestamp)
    calls: StatReloader.snapshot_files
  L347 StatReloader.snapshot_files(self)
    called by: StatReloader.loop_files
[#20] django/utils/_os.py
  L34 symlinks_supported()
    calls: Query.join, join
[#21] django/contrib/staticfiles/storage.py
  L256 HashedFilesMixin._post_process(self, paths, adjustable_paths, hashed_files)
    calls: FileSystemStorage._save, InMemoryUploadedFile.open, HashedFilesMixin.hashed_name
  L83 HashedFilesMixin.hashed_name(self, name, content=None, filename=None)
    calls: InMemoryUploadedFile.open, Storage.exists
    called by: HashedFilesMixin._post_process
  L72 HashedFilesMixin.file_hash(self, name, content=None)
    calls: InMemoryUploadedFile.chunks, File.chunks
    called by: HashedFilesMixin.hashed_name
  L154 HashedFilesMixin.url_converter(self, name, hashed_files, template=None)
    calls: Query.join, join
    called by: HashedFilesMixin._post_process
[#22] django/urls/resolvers.py
  L569 URLResolver.url_patterns(self)
[#23] django/contrib/admin/bin/compress.py
  L17 main()
    calls: Storage.exists, WKTWriter.write, WKBWriter.write
[#24] django/core/files/base.py
  L32 File.size(self)
  L48 File.chunks(self, chunk_size=None)
    called by: FileSystemStorage._save, HashedFilesMixin.file_hash
  [bridge] L143 ContentFile.write(self, data)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
[#25] django/core/mail/message.py
  L325 EmailMessage.attach_file(self, path, mimetype=None)
    calls: InMemoryUploadedFile.open
[#26] django/contrib/gis/utils/ogrinspect.py
  L51 ogrinspect(*args, **kwargs)
    calls: Query.join, join
[#27] django/db/migrations/questioner.py
  L25 MigrationQuestioner.ask_initial(self, app_label)
[#28] django/contrib/staticfiles/finders.py
  L30 BaseFinder.find(self, path, all=False)
[#29] django/forms/models.py
  L31 construct_instance(form, instance, fields=None, exclude=None)
[#30] django/core/cache/backends/filebased.py
  L46 FileBasedCache.set(self, key, value, timeout=DEFAULT_TIMEOUT, version=None)
    calls: file_move_safe, FileBasedCache._key_to_file
  L151 FileBasedCache._list_cache_files(self)
    calls: Storage.exists, Query.join, join
  L118 FileBasedCache._key_to_file(self, key, version=None)
    calls: Query.join, join
    called by: FileBasedCache.set
[#31] django/core/files/temp.py
  L37 TemporaryFile.__init__(self, mode='w+b', bufsize=-1, suffix='', prefix='', dir=None)
  L48 TemporaryFile.close(self)
[#32] django/conf/__init__.py
  L131 Settings.__init__(self, settings_module)
    calls: Storage.exists
  L116 LazySettings.FILE_CHARSET(self)
[#33] django/contrib/gis/geoip2/base.py
  L46 GeoIP2.__init__(self, path=None, cache=0, country=None, city=None)
[#34] django/db/models/sql/query.py
  [bridge] L898 Query.join(self, join, reuse=None, reuse_with_filtered_relation=False)
    called by: MultiPartParser.parse, Storage.get_available_name, encode_multipart
[#35] django/template/defaultfilters.py
  [bridge] L525 join(value, arg, autoescape=True)
    called by: MultiPartParser.parse, Storage.get_available_name, encode_multipart
[#36] django/contrib/gis/geos/prototypes/io.py
  [bridge] L175 WKTWriter.write(self, geom)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
  [bridge] L234 WKBWriter.write(self, geom)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
[#37] django/core/management/base.py
  [bridge] L140 OutputWrapper.write(self, msg, style_func=None, ending=None)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
[#38] django/http/response.py
  [bridge] L253 HttpResponseBase.write(self, content)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
  [bridge] L327 HttpResponse.write(self, content)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
[#39] django/utils/feedgenerator.py
  [bridge] L145 SyndicationFeed.write(self, outfile, encoding)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
```

## Pure 10k model response

```text
REASONING: The issue is related to the permissions of files uploaded to the Django FileSystemStorage. The problem arises because the tempfile.NamedTemporaryFile + os.rename sequence causes the resulting file permissions to be 0o0600 on some systems, which is inconsistent with the default behavior of the FileSystemStorage. To fix this, we need to ensure that the permissions are set correctly when the file is moved from the temporary location to the final destination.

FILES:
django/core/files/uploadedfile.py
django/core/files/uploadhandler.py
django/core/files/storage.py
django/contrib/sessions/backends/file.py
django/core/files/move.py
django/forms/fields.py
django/db/models/fields/files.py
django/http/multipartparser.py
django/utils/archive.py
django/forms/widgets.py
django/core/files/images.py
django/test/client.py
django/contrib/staticfiles/management/commands/collectstatic.py
django/utils/encoding.py
django/core/management/commands/makemessages.py
django/core/mail/backends/filebased.py
django/http/request.py
django/core/management/commands/compilemessages.py
django/utils/autoreload.py
django/utils/_os.py
django/contrib/staticfiles/storage.py
django/urls/resolvers.py
django/contrib/admin/bin/compress.py
django/core/files/base.py
django/core/mail/message.py
django/contrib/gis/utils/ogrinspect.py
django/db/migrations/questioner.py
django/contrib/staticfiles/finders.py
django/forms/models.py
django/core/cache/backends/filebased.py
django/core/files/temp.py
django/conf/__init__.py
django/contrib/gis/geoip2/base.py
django/db/models/sql/query.py
django/template/defaultfilters.py
django/contrib/gis/geos/prototypes/io.py
django/core/management/base.py
django/http/response.py
django/utils/feedgenerator.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Set default FILE_UPLOAD_PERMISSION to 0o644.
Description
	
Hello,
As far as I can see, the ​File Uploads documentation page does not mention any permission issues.
What I would like to see is a warning that in absence of explicitly configured FILE_UPLOAD_PERMISSIONS, the permissions for a file uploaded to FileSystemStorage might not be consistent depending on whether a MemoryUploadedFile or a TemporaryUploadedFile was used for temporary storage of the uploaded data (which, with the default FILE_UPLOAD_HANDLERS, in turn depends on the uploaded data size).
The tempfile.NamedTemporaryFile + os.rename sequence causes the resulting file permissions to be 0o0600 on some systems (I experience it here on CentOS 7.4.1708 and Python 3.6.5). In all probability, the implementation of Python's built-in tempfile module explicitly sets such permissions for temporary files due to security considerations.
I found mentions of this issue ​on GitHub, but did not manage to find any existing bug report in Django's bug tracker.

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
django/core/files/uploadedfile.py
  L59 TemporaryUploadedFile.__init__(self, name, content_type, size, charset, content_type_extra=None)
  L68 TemporaryUploadedFile.close(self)
  L64 TemporaryUploadedFile.temporary_file_path(self)
    called by: FileSystemStorage._save, ImageField.to_python
  L38 UploadedFile._set_name(self, name)
  L90 InMemoryUploadedFile.chunks(self, chunk_size=None)
    called by: FileSystemStorage._save, HashedFilesMixin.file_hash
  L108 SimpleUploadedFile.from_dict(cls, file_dict)
  L86 InMemoryUploadedFile.open(self, mode=None)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
  L94 InMemoryUploadedFile.multiple_chunks(self, chunk_size=None)
  L82 InMemoryUploadedFile.__init__(self, file, field_name, name, content_type, size, charset, content_type_extra=None)
  L25 UploadedFile.__init__(self, file=None, name=None, content_type=None, size=None, charset=None, content_type_extra=None)
  L35 UploadedFile._get_name(self)
django/core/files/uploadhandler.py
  L135 TemporaryFileUploadHandler.new_file(self, *args, **kwargs)
    calls: FileUploadHandler.new_file
    called by: MultiPartParser.parse
    overrides: FileUploadHandler.new_file
  L114 FileUploadHandler.file_complete(self, file_size)
    called by: MultiPartParser.handle_file_complete
  L178 MemoryFileUploadHandler.file_complete(self, file_size)
    called by: MultiPartParser.handle_file_complete
    overrides: FileUploadHandler.file_complete
  L145 TemporaryFileUploadHandler.file_complete(self, file_size)
    called by: MultiPartParser.handle_file_complete
    overrides: FileUploadHandler.file_complete
  L195 load_handler(path, *args, **kwargs)
    called by: HttpRequest._initialize_handlers
  L156 MemoryFileUploadHandler.handle_raw_input(self, input_data, META, content_length, boundary, encoding=None)
    called by: MultiPartParser.parse
  L107 FileUploadHandler.receive_data_chunk(self, raw_data, start)
    called by: MultiPartParser.parse
  L142 TemporaryFileUploadHandler.receive_data_chunk(self, raw_data, start)
    calls: WKTWriter.write
    called by: MultiPartParser.parse
    overrides: FileUploadHandler.receive_data_chunk
  L171 MemoryFileUploadHandler.receive_data_chunk(self, raw_data, start)
    calls: WKTWriter.write
    called by: MultiPartParser.parse
    overrides: FileUploadHandler.receive_data_chunk
  L93 FileUploadHandler.new_file(self, field_name, file_name, content_type, content_length, charset=None, content_type_extra=None)
    called by: TemporaryFileUploadHandler.new_file, MultiPartParser.parse, MemoryFileUploadHandler.new_file
  L165 MemoryFileUploadHandler.new_file(self, *args, **kwargs)
    calls: TemporaryFileUploadHandler.new_file
    called by: TemporaryFileUploadHandler.new_file, MultiPartParser.parse
django/core/files/storage.py
  L226 FileSystemStorage._save(self, name, content)
    calls: TemporaryUploadedFile.temporary_file_path, file_move_safe, Storage.get_available_name
  L216 FileSystemStorage.file_permissions_mode(self)
  L220 FileSystemStorage.directory_permissions_mode(self)
  L186 FileSystemStorage._clear_cached_properties(self, setting, **kwargs)
  L63 Storage.get_available_name(self, name, max_length=None)
    calls: Storage.exists
    called by: FileSystemStorage._save, Storage.save
  L289 FileSystemStorage.delete(self, name)
  L178 FileSystemStorage.__init__(self, location=None, base_url=None, file_permissions_mode=None, directory_permissions_mode=None)
  L38 Storage.save(self, name, content, max_length=None)
    calls: FileSystemStorage._save, Storage.get_available_name
  L103 Storage.path(self, name)
    called by: Command.delete_file, Command.link_file, Command.copy_file
  L94 Storage.generate_filename(self, filename)
    calls: Query.join, join
    called by: FileField.generate_filename
  L120 Storage.exists(self, name)
    called by: Storage.get_available_name, Command.delete_file, HashedFilesMixin._post_process
  L319 FileSystemStorage.size(self, name)
django/contrib/sessions/backends/file.py
  L111 SessionStore.save(self, must_create=False)
    calls: InMemoryUploadedFile.open, SessionStore._key_to_file, WKTWriter.write
  L26 SessionStore._get_storage_path(cls)
    called by: SessionStore.clear_expired
  L75 SessionStore.load(self)
    calls: SessionStore._key_to_file
    called by: SessionStore.clear_expired
  L41 SessionStore._key_to_file(self, session_key=None)
    calls: Query.join
    called by: SessionStore.save, SessionStore.load
  L189 SessionStore.clear_expired(cls)
    calls: SessionStore._get_storage_path, SessionStore.load
django/core/files/move.py
  L30 file_move_safe(old_file_name, new_file_name, chunk_size=1024 * 64, allow_overwrite=False)
    calls: InMemoryUploadedFile.open
    called by: FileSystemStorage._save, FileBasedCache.set
django/forms/fields.py
  L605 ImageField.to_python(self, data)
    calls: TemporaryUploadedFile.temporary_file_path, InMemoryUploadedFile.open
    overrides: FileField.to_python
  L547 FileField.to_python(self, data)
  L153 Field.bound_data(self, data, initial)
  L568 FileField.clean(self, data, initial=None)
django/db/models/fields/files.py
  L150 FileDescriptor.__get__(self, instance, cls=None)
  L295 FileField.generate_filename(self, instance, filename)
    calls: Storage.generate_filename, Query.join, join
  L223 FileField.__init__(self, verbose_name=None, name=None, upload_to='', storage=None, **kwargs)
  L125 FieldFile.__getstate__(self)
  L332 ImageFileDescriptor.__set__(self, instance, value)
    calls: ImageField.update_dimension_fields
  L405 ImageField.update_dimension_fields(self, instance, force=False, *args, **kwargs)
    called by: ImageFileDescriptor.__set__
  L265 FileField.deconstruct(self)
  L284 FileField.pre_save(self, model_instance, add)
  L251 FileField._check_upload_to(self)
django/http/multipartparser.py
  L100 MultiPartParser.parse(self)
    calls: TemporaryFileUploadHandler.new_file, MultiPartParser._close_files, MultiPartParser.handle_file_complete
  L300 MultiPartParser._close_files(self)
    called by: MultiPartParser.parse
  L285 MultiPartParser.handle_file_complete(self, old_field_name, counters)
    calls: FileUploadHandler.file_complete, MemoryFileUploadHandler.file_complete
    called by: MultiPartParser.parse
  L49 MultiPartParser.__init__(self, META, input_data, upload_handlers, encoding=None)
django/utils/archive.py
  L101 BaseArchive._copy_permissions(mode, filename)
django/forms/widgets.py
  L428 ClearableFileInput.value_from_datadict(self, data, files, name)
django/core/files/images.py
  L33 get_image_dimensions(file_or_path, close=False)
django/test/client.py
  L228 encode_file(boundary, key, file)
    called by: encode_multipart
  L174 encode_multipart(boundary, data)
    calls: encode_file, Query.join, join
  [bridge] L77 FakePayload.write(self, content)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
django/contrib/staticfiles/management/commands/collectstatic.py
  L244 Command.delete_file(self, path, prefixed_path, source_storage)
    calls: Storage.path
    called by: Command.link_file, Command.copy_file
  L294 Command.link_file(self, path, prefixed_path, source_storage)
    calls: Command.delete_file, Storage.path
  L330 Command.copy_file(self, path, prefixed_path, source_storage)
    calls: Command.delete_file, InMemoryUploadedFile.open, Storage.path
  L85 Command.collect(self)
    calls: Query.join, join, WKTWriter.write
django/utils/encoding.py
  L236 filepath_to_uri(path)
django/core/management/commands/makemessages.py
  L497 Command.process_locale_dir(self, locale_dir, files)
    calls: BuildFile.cleanup, Query.join, join
  L450 Command.find_files(self, root)
    calls: Query.join, join, WKTWriter.write
  L143 BuildFile.cleanup(self)
    calls: Storage.exists
    called by: Command.process_locale_dir
django/core/mail/backends/filebased.py
  L14 EmailBackend.__init__(self, *args, file_path=None, **kwargs)
django/http/request.py
  L265 HttpRequest.parse_file_upload(self, META, post_data)
    calls: MultiPartParser.parse
  L248 HttpRequest._initialize_handlers(self)
    calls: load_handler
django/core/management/commands/compilemessages.py
  L117 Command.compile_messages(self, locations)
    calls: Query.join, join, WKTWriter.write
django/utils/autoreload.py
  L184 get_child_arguments()
  L96 iter_all_python_module_files()
  L326 StatReloader.loop_files(self, previous_times, previous_timestamp)
    calls: StatReloader.snapshot_files
  L347 StatReloader.snapshot_files(self)
    called by: StatReloader.loop_files
django/utils/_os.py
  L34 symlinks_supported()
    calls: Query.join, join
django/contrib/staticfiles/storage.py
  L256 HashedFilesMixin._post_process(self, paths, adjustable_paths, hashed_files)
    calls: FileSystemStorage._save, InMemoryUploadedFile.open, HashedFilesMixin.hashed_name
  L83 HashedFilesMixin.hashed_name(self, name, content=None, filename=None)
    calls: InMemoryUploadedFile.open, Storage.exists
    called by: HashedFilesMixin._post_process
  L72 HashedFilesMixin.file_hash(self, name, content=None)
    calls: InMemoryUploadedFile.chunks, File.chunks
    called by: HashedFilesMixin.hashed_name
  L154 HashedFilesMixin.url_converter(self, name, hashed_files, template=None)
    calls: Query.join, join
    called by: HashedFilesMixin._post_process
django/urls/resolvers.py
  L569 URLResolver.url_patterns(self)
django/contrib/admin/bin/compress.py
  L17 main()
    calls: Storage.exists, WKTWriter.write, WKBWriter.write
django/core/files/base.py
  L32 File.size(self)
  L48 File.chunks(self, chunk_size=None)
    called by: FileSystemStorage._save, HashedFilesMixin.file_hash
  [bridge] L143 ContentFile.write(self, data)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
django/core/mail/message.py
  L325 EmailMessage.attach_file(self, path, mimetype=None)
    calls: InMemoryUploadedFile.open
django/contrib/gis/utils/ogrinspect.py
  L51 ogrinspect(*args, **kwargs)
    calls: Query.join, join
django/db/migrations/questioner.py
  L25 MigrationQuestioner.ask_initial(self, app_label)
django/contrib/staticfiles/finders.py
  L30 BaseFinder.find(self, path, all=False)
django/forms/models.py
  L31 construct_instance(form, instance, fields=None, exclude=None)
django/core/cache/backends/filebased.py
  L46 FileBasedCache.set(self, key, value, timeout=DEFAULT_TIMEOUT, version=None)
    calls: file_move_safe, FileBasedCache._key_to_file
  L151 FileBasedCache._list_cache_files(self)
    calls: Storage.exists, Query.join, join
  L118 FileBasedCache._key_to_file(self, key, version=None)
    calls: Query.join, join
    called by: FileBasedCache.set
django/core/files/temp.py
  L37 TemporaryFile.__init__(self, mode='w+b', bufsize=-1, suffix='', prefix='', dir=None)
  L48 TemporaryFile.close(self)
django/conf/__init__.py
  L131 Settings.__init__(self, settings_module)
    calls: Storage.exists
  L116 LazySettings.FILE_CHARSET(self)
django/contrib/gis/geoip2/base.py
  L46 GeoIP2.__init__(self, path=None, cache=0, country=None, city=None)
django/db/models/sql/query.py
  [bridge] L898 Query.join(self, join, reuse=None, reuse_with_filtered_relation=False)
    called by: MultiPartParser.parse, Storage.get_available_name, encode_multipart
django/template/defaultfilters.py
  [bridge] L525 join(value, arg, autoescape=True)
    called by: MultiPartParser.parse, Storage.get_available_name, encode_multipart
django/contrib/gis/geos/prototypes/io.py
  [bridge] L175 WKTWriter.write(self, geom)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
  [bridge] L234 WKBWriter.write(self, geom)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
django/core/management/base.py
  [bridge] L140 OutputWrapper.write(self, msg, style_func=None, ending=None)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
django/http/response.py
  [bridge] L253 HttpResponseBase.write(self, content)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
  [bridge] L327 HttpResponse.write(self, content)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
django/utils/feedgenerator.py
  [bridge] L145 SyndicationFeed.write(self, outfile, encoding)
    called by: FileSystemStorage._save, SessionStore.save, file_move_safe
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
