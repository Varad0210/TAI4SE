# psf__requests-863 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `requests/models.py` |
| Gold in BM25 view | ✅ #3 of 28 files |
| View tokens | 1838 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `requests/hooks.py` |
| SWE-agent `none` | ✅ | submitted | 7 | `requests/models.py` |
| SWE-agent `mask` | ✅ | submitted | 6 | `requests/models.py` |
| SWE-agent `custom` | ✅ | submitted | 6 | `requests/models.py` |

## Issue

```text
Allow lists in the dict values of the hooks argument
Currently the Request class has a .register_hook() method but it parses the dictionary it expects from it's hooks argument weirdly: the argument can only specify one hook function per hook.  If you pass in a list of hook functions per hook the code in Request.**init**() will wrap the list in a list which then fails when the hooks are consumed (since a list is not callable).  This is especially annoying since you can not use multiple hooks from a session.  The only way to get multiple hooks now is to create the request object without sending it, then call .register_hook() multiple times and then finally call .send().

This would all be much easier if Request.**init**() parsed the hooks parameter in a way that it accepts lists as it's values.


```

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] requests/hooks.py
  L32 dispatch_hook(key, hooks, hook_data)
[#2] requests/sessions.py
  L121 Session.request(self, method, url, params=None, data=None, headers=None, cookies=None, files=None, auth=None, timeout=None, allow_redirects=True, proxies=None, hooks=None, return_response=True, config=None, prefetch=None, verify=None, cert=None)
  L63 Session.__init__(self, headers=None, cookies=None, auth=None, timeout=None, proxies=None, hooks=None, params=None, config=None, prefetch=True, verify=True, cert=None)
  L22 merge_kwargs(local_kwarg, default_kwarg)
  L276 Session.post(self, url, data=None, **kwargs)
  L286 Session.put(self, url, data=None, **kwargs)
  L296 Session.patch(self, url, data=None, **kwargs)
[#3] requests/models.py  ◀ GOLD
  L463 Request.register_hook(self, event, hook)  ◀ GOLD
  L48 Request.__init__(self, url=None, headers=dict(), files=None, method=None, data=dict(), params=dict(), auth=None, cookies=None, timeout=None, redirect=False, allow_redirects=False, proxies=None, hooks=None, config=None, prefetch=True, _poolmanager=None, verify=None, session=None, cert=None)  ◀ GOLD
  L468 Request.deregister_hook(self, event, hook)  ◀ GOLD
  L479 Request.send(self, anyway=False, prefetch=None)  ◀ GOLD
  L672 Response.__init__(self)  ◀ GOLD
  L182 Request._build_response(self, resp)  ◀ GOLD
  L321 Request._encode_params(data)  ◀ GOLD
  L345 Request._encode_files(self, files)  ◀ GOLD
  L783 Response.content(self)  ◀ GOLD
  L730 Response.iter_content(self, chunk_size=1, decode_unicode=False)  ◀ GOLD
[#4] requests/api.py
  L19 request(method, url, **kwargs)
  L90 post(url, data=None, **kwargs)
  L101 put(url, data=None, **kwargs)
  L112 patch(url, data=None, **kwargs)
[#5] requests/utils.py
  L166 parse_list_header(value)
  L197 parse_dict_header(value)
  L117 from_key_val_list(value)
  L140 to_key_val_list(value)
  L231 unquote_header_value(value, is_filename=False)
  L493 requote_uri(uri)
  L306 dict_from_cookiejar(cj)
  L255 header_expand(headers)
[#6] requests/packages/urllib3/connectionpool.py
  L327 HTTPConnectionPool.urlopen(self, method, url, body=None, headers=None, retries=3, redirect=True, assert_same_host=True, timeout=_Default, pool_timeout=None, release_conn=None, **response_kw)
  L235 HTTPConnectionPool._put_conn(self, conn)
  L202 HTTPConnectionPool._get_conn(self, timeout=None)
[#7] requests/packages/oauthlib/oauth1/rfc5849/__init__.py
  L148 Client.sign(self, uri, http_method=u'GET', body=None, headers=None)
  L591 Server.validate_realm(self, client_key, access_token, uri=None, required_realm=None)
  L114 Client._render(self, request, formencode=False)
  L615 Server.verify_request(self, uri, http_method=u'GET', body=None, headers=None, require_resource_owner=True, require_verifier=False, require_realm=False, required_realm=None)
  L404 Server.get_request_token_secret(self, client_key, request_token)
  L565 Server.validate_redirect_uri(self, client_key, redirect_uri)
  L508 Server.validate_request_token(self, client_key, request_token)
  L548 Server.validate_timestamp_and_nonce(self, client_key, timestamp, nonce, request_token=None, access_token=None)
  L414 Server.get_access_token_secret(self, client_key, access_token)
  L489 Server.validate_client_key(self, client_key)
  L528 Server.validate_access_token(self, client_key, access_token)
  L582 Server.validate_requested_realm(self, client_key, realm)
  L604 Server.validate_verifier(self, client_key, request_token, verifier)
  L378 Server.get_client_secret(self, client_key)
  L444 Server.get_rsa_key(self, client_key)
[#8] requests/auth.py
  L72 OAuth1.__call__(self, r)
  L254 HTTPDigestAuth.__call__(self, r)
  L380 HTTPKerberosAuth.__call__(self, r)
  L229 HTTPDigestAuth.handle_401(self, r)
  L48 AuthBase.__call__(self, r)
  L376 HTTPKerberosAuth.deregister(self, r)
[#9] requests/packages/urllib3/request.py
  L82 RequestMethods.request_encode_body(self, method, url, fields=None, headers=None, encode_multipart=True, multipart_boundary=None, **urlopen_kw)
  L51 RequestMethods.request(self, method, url, fields=None, headers=None, **urlopen_kw)
[#10] requests/packages/oauthlib/oauth2/draft25/parameters.py
  L95 parse_authorization_code_response(uri, state=None)
  L139 parse_implicit_response(uri, state=None, scope=None)
  L181 parse_token_response(body, scope=None)
  L66 prepare_token_request(grant_type, body=u'', **kwargs)
[#11] requests/packages/oauthlib/oauth1/rfc5849/signature.py
  L170 collect_parameters(uri_query='', body=[], headers=None, exclude_oauth_signature=True)
  L98 normalize_base_string_uri(uri)
  L469 sign_plaintext(client_secret, resource_owner_secret)
  L391 sign_hmac_sha1(base_string, client_secret, resource_owner_secret)
[#12] requests/packages/oauthlib/oauth2/draft25/__init__.py
  L228 WebApplicationClient.parse_request_uri_response(self, uri, state=None)
  L334 UserAgentClient.parse_request_uri_response(self, uri, state=None, scope=None)
  L204 WebApplicationClient.prepare_request_body(self, code, body=u'', redirect_uri=None, **kwargs)
  L39 Client.add_token(self, uri, http_method=u'GET', body=None, headers=None, token_placement=AUTH_HEADER)
[#13] requests/packages/urllib3/_collections.py
  L81 RecentlyUsedContainer.clear(self)
[#14] requests/cookies.py
  L192 RequestsCookieJar.items(self)
  L217 RequestsCookieJar.multiple_domains(self)
  L60 MockRequest.add_header(self, key, val)
  L92 extract_cookies_to_jar(jar, request, response)
  L184 RequestsCookieJar.values(self)
  L266 RequestsCookieJar._find_no_duplicates(self, name, domain=None, path=None)
  L302 create_cookie(name, value, **kwargs)
  L176 RequestsCookieJar.keys(self)
  L201 RequestsCookieJar.list_domains(self)
  L209 RequestsCookieJar.list_paths(self)
  L227 RequestsCookieJar.get_dict(self, domain=None, path=None)
  L160 RequestsCookieJar.set(self, name, value, **kwargs)
[#15] requests/packages/urllib3/response.py
  L112 HTTPResponse.read(self, amt=None, decode_content=None, cache_content=False)
[#16] requests/safe_mode.py
  L20 catch_exceptions_if_in_safe_mode(function)
[#17] requests/packages/urllib3/poolmanager.py
  L102 PoolManager.urlopen(self, method, url, redirect=True, **kw)
[#18] requests/packages/chardet2/jpcntx.py
  L134 JapaneseContextAnalysis.feed(self, aBuf, aLen)
[#19] requests/packages/urllib3/filepost.py
  L42 encode_multipart_formdata(fields, boundary=None)
[#20] requests/packages/chardet/hebrewprober.py
  L188 HebrewProber.feed(self, aBuf)
  L175 HebrewProber.is_non_final(self, c)
[#21] requests/packages/chardet2/hebrewprober.py
  L188 HebrewProber.feed(self, aBuf)
  L175 HebrewProber.is_non_final(self, c)
[#22] requests/packages/oauthlib/oauth1/rfc5849/parameters.py
  L90 _append_params(oauth_params, params)
  L21 prepare_headers(oauth_params, headers=None, realm=None)
[#23] requests/packages/urllib3/util.py
  L223 is_connection_dropped(conn)
  L84 parse_url(url)
[#24] requests/packages/oauthlib/common.py
  L102 extract_params(raw)
  L72 urldecode(query)
  L158 generate_token(length=30, chars=UNICODE_ASCII_CHARACTER_SET)
[#25] requests/packages/oauthlib/oauth1/rfc5849/utils.py
  L20 filter_params(target)
[#26] requests/packages/urllib3/__init__.py
  L40 add_stderr_logger(level=logging.DEBUG)
[#27] requests/packages/chardet2/chardistribution.py
  L85 CharDistributionAnalysis.get_order(self, aBuf)
[#28] requests/packages/oauthlib/oauth2/draft25/tokens.py
  L21 prepare_mac_header(token, uri, key, http_method, nonce=None, headers=None, body=None, ext=u'', hash_algorithm=u'hmac-sha-1')
```

## Pure 10k model response

```text
REASONING: The issue describes a problem with the `hooks` argument in the `Request` class, specifically how it handles lists of hook functions. The solution involves modifying the `dispatch_hook` method in the `hooks.py` file to correctly handle lists of hook functions.

FILES:
requests/hooks.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
Allow lists in the dict values of the hooks argument
Currently the Request class has a .register_hook() method but it parses the dictionary it expects from it's hooks argument weirdly: the argument can only specify one hook function per hook.  If you pass in a list of hook functions per hook the code in Request.**init**() will wrap the list in a list which then fails when the hooks are consumed (since a list is not callable).  This is especially annoying since you can not use multiple hooks from a session.  The only way to get multiple hooks now is to create the request object without sending it, then call .register_hook() multiple times and then finally call .send().

This would all be much easier if Request.**init**() parsed the hooks parameter in a way that it accepts lists as it's values.


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
requests/hooks.py
  L32 dispatch_hook(key, hooks, hook_data)
requests/sessions.py
  L121 Session.request(self, method, url, params=None, data=None, headers=None, cookies=None, files=None, auth=None, timeout=None, allow_redirects=True, proxies=None, hooks=None, return_response=True, config=None, prefetch=None, verify=None, cert=None)
  L63 Session.__init__(self, headers=None, cookies=None, auth=None, timeout=None, proxies=None, hooks=None, params=None, config=None, prefetch=True, verify=True, cert=None)
  L22 merge_kwargs(local_kwarg, default_kwarg)
  L276 Session.post(self, url, data=None, **kwargs)
  L286 Session.put(self, url, data=None, **kwargs)
  L296 Session.patch(self, url, data=None, **kwargs)
requests/models.py
  L463 Request.register_hook(self, event, hook)
  L48 Request.__init__(self, url=None, headers=dict(), files=None, method=None, data=dict(), params=dict(), auth=None, cookies=None, timeout=None, redirect=False, allow_redirects=False, proxies=None, hooks=None, config=None, prefetch=True, _poolmanager=None, verify=None, session=None, cert=None)
  L468 Request.deregister_hook(self, event, hook)
  L479 Request.send(self, anyway=False, prefetch=None)
  L672 Response.__init__(self)
  L182 Request._build_response(self, resp)
  L321 Request._encode_params(data)
  L345 Request._encode_files(self, files)
  L783 Response.content(self)
  L730 Response.iter_content(self, chunk_size=1, decode_unicode=False)
requests/api.py
  L19 request(method, url, **kwargs)
  L90 post(url, data=None, **kwargs)
  L101 put(url, data=None, **kwargs)
  L112 patch(url, data=None, **kwargs)
requests/utils.py
  L166 parse_list_header(value)
  L197 parse_dict_header(value)
  L117 from_key_val_list(value)
  L140 to_key_val_list(value)
  L231 unquote_header_value(value, is_filename=False)
  L493 requote_uri(uri)
  L306 dict_from_cookiejar(cj)
  L255 header_expand(headers)
requests/packages/urllib3/connectionpool.py
  L327 HTTPConnectionPool.urlopen(self, method, url, body=None, headers=None, retries=3, redirect=True, assert_same_host=True, timeout=_Default, pool_timeout=None, release_conn=None, **response_kw)
  L235 HTTPConnectionPool._put_conn(self, conn)
  L202 HTTPConnectionPool._get_conn(self, timeout=None)
requests/packages/oauthlib/oauth1/rfc5849/__init__.py
  L148 Client.sign(self, uri, http_method=u'GET', body=None, headers=None)
  L591 Server.validate_realm(self, client_key, access_token, uri=None, required_realm=None)
  L114 Client._render(self, request, formencode=False)
  L615 Server.verify_request(self, uri, http_method=u'GET', body=None, headers=None, require_resource_owner=True, require_verifier=False, require_realm=False, required_realm=None)
  L404 Server.get_request_token_secret(self, client_key, request_token)
  L565 Server.validate_redirect_uri(self, client_key, redirect_uri)
  L508 Server.validate_request_token(self, client_key, request_token)
  L548 Server.validate_timestamp_and_nonce(self, client_key, timestamp, nonce, request_token=None, access_token=None)
  L414 Server.get_access_token_secret(self, client_key, access_token)
  L489 Server.validate_client_key(self, client_key)
  L528 Server.validate_access_token(self, client_key, access_token)
  L582 Server.validate_requested_realm(self, client_key, realm)
  L604 Server.validate_verifier(self, client_key, request_token, verifier)
  L378 Server.get_client_secret(self, client_key)
  L444 Server.get_rsa_key(self, client_key)
requests/auth.py
  L72 OAuth1.__call__(self, r)
  L254 HTTPDigestAuth.__call__(self, r)
  L380 HTTPKerberosAuth.__call__(self, r)
  L229 HTTPDigestAuth.handle_401(self, r)
  L48 AuthBase.__call__(self, r)
  L376 HTTPKerberosAuth.deregister(self, r)
requests/packages/urllib3/request.py
  L82 RequestMethods.request_encode_body(self, method, url, fields=None, headers=None, encode_multipart=True, multipart_boundary=None, **urlopen_kw)
  L51 RequestMethods.request(self, method, url, fields=None, headers=None, **urlopen_kw)
requests/packages/oauthlib/oauth2/draft25/parameters.py
  L95 parse_authorization_code_response(uri, state=None)
  L139 parse_implicit_response(uri, state=None, scope=None)
  L181 parse_token_response(body, scope=None)
  L66 prepare_token_request(grant_type, body=u'', **kwargs)
requests/packages/oauthlib/oauth1/rfc5849/signature.py
  L170 collect_parameters(uri_query='', body=[], headers=None, exclude_oauth_signature=True)
  L98 normalize_base_string_uri(uri)
  L469 sign_plaintext(client_secret, resource_owner_secret)
  L391 sign_hmac_sha1(base_string, client_secret, resource_owner_secret)
requests/packages/oauthlib/oauth2/draft25/__init__.py
  L228 WebApplicationClient.parse_request_uri_response(self, uri, state=None)
  L334 UserAgentClient.parse_request_uri_response(self, uri, state=None, scope=None)
  L204 WebApplicationClient.prepare_request_body(self, code, body=u'', redirect_uri=None, **kwargs)
  L39 Client.add_token(self, uri, http_method=u'GET', body=None, headers=None, token_placement=AUTH_HEADER)
requests/packages/urllib3/_collections.py
  L81 RecentlyUsedContainer.clear(self)
requests/cookies.py
  L192 RequestsCookieJar.items(self)
  L217 RequestsCookieJar.multiple_domains(self)
  L60 MockRequest.add_header(self, key, val)
  L92 extract_cookies_to_jar(jar, request, response)
  L184 RequestsCookieJar.values(self)
  L266 RequestsCookieJar._find_no_duplicates(self, name, domain=None, path=None)
  L302 create_cookie(name, value, **kwargs)
  L176 RequestsCookieJar.keys(self)
  L201 RequestsCookieJar.list_domains(self)
  L209 RequestsCookieJar.list_paths(self)
  L227 RequestsCookieJar.get_dict(self, domain=None, path=None)
  L160 RequestsCookieJar.set(self, name, value, **kwargs)
requests/packages/urllib3/response.py
  L112 HTTPResponse.read(self, amt=None, decode_content=None, cache_content=False)
requests/safe_mode.py
  L20 catch_exceptions_if_in_safe_mode(function)
requests/packages/urllib3/poolmanager.py
  L102 PoolManager.urlopen(self, method, url, redirect=True, **kw)
requests/packages/chardet2/jpcntx.py
  L134 JapaneseContextAnalysis.feed(self, aBuf, aLen)
requests/packages/urllib3/filepost.py
  L42 encode_multipart_formdata(fields, boundary=None)
requests/packages/chardet/hebrewprober.py
  L188 HebrewProber.feed(self, aBuf)
  L175 HebrewProber.is_non_final(self, c)
requests/packages/chardet2/hebrewprober.py
  L188 HebrewProber.feed(self, aBuf)
  L175 HebrewProber.is_non_final(self, c)
requests/packages/oauthlib/oauth1/rfc5849/parameters.py
  L90 _append_params(oauth_params, params)
  L21 prepare_headers(oauth_params, headers=None, realm=None)
requests/packages/urllib3/util.py
  L223 is_connection_dropped(conn)
  L84 parse_url(url)
requests/packages/oauthlib/common.py
  L102 extract_params(raw)
  L72 urldecode(query)
  L158 generate_token(length=30, chars=UNICODE_ASCII_CHARACTER_SET)
requests/packages/oauthlib/oauth1/rfc5849/utils.py
  L20 filter_params(target)
requests/packages/urllib3/__init__.py
  L40 add_stderr_logger(level=logging.DEBUG)
requests/packages/chardet2/chardistribution.py
  L85 CharDistributionAnalysis.get_order(self, aBuf)
requests/packages/oauthlib/oauth2/draft25/tokens.py
  L21 prepare_mac_header(token, uri, key, http_method, nonce=None, headers=None, body=None, ext=u'', hash_algorithm=u'hmac-sha-1')
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
