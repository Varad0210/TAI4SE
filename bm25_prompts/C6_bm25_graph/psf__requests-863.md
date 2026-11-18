# psf__requests-863 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `requests/models.py` |
| Gold in BM25 view | ✅ #3 of 30 files |
| View tokens | 3299 |
| SWE-agent hit@1 (`path_compatible`) | 2/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `requests/hooks.py` |
| SWE-agent `none` | ✅ | submitted | 6 | `requests/models.py` |
| SWE-agent `mask` | ✅ | submitted | 4 | `requests/models.py` |
| SWE-agent `custom` | ❌ | submitted | 9 | `requests/sessions.py` |

## Issue

```text
Allow lists in the dict values of the hooks argument
Currently the Request class has a .register_hook() method but it parses the dictionary it expects from it's hooks argument weirdly: the argument can only specify one hook function per hook.  If you pass in a list of hook functions per hook the code in Request.**init**() will wrap the list in a list which then fails when the hooks are consumed (since a list is not callable).  This is especially annoying since you can not use multiple hooks from a session.  The only way to get multiple hooks now is to create the request object without sending it, then call .register_hook() multiple times and then finally call .send().

This would all be much easier if Request.**init**() parsed the hooks parameter in a way that it accepts lists as it's values.


```

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] requests/hooks.py
  L32 dispatch_hook(key, hooks, hook_data)
    calls: get
    called by: Session.request, Request.send
[#2] requests/sessions.py
  L121 Session.request(self, method, url, params=None, data=None, headers=None, cookies=None, files=None, auth=None, timeout=None, allow_redirects=True, proxies=None, hooks=None, return_response=True, config=None, prefetch=None, verify=None, cert=None)
    calls: dispatch_hook, Request.send
    called by: request
  L63 Session.__init__(self, headers=None, cookies=None, auth=None, timeout=None, proxies=None, hooks=None, params=None, config=None, prefetch=True, verify=True, cert=None)
    calls: from_key_val_list, RequestsCookieJar.items, OrderedDict.items
  L22 merge_kwargs(local_kwarg, default_kwarg)
    calls: from_key_val_list, RequestsCookieJar.items
    called by: Session.request
  L276 Session.post(self, url, data=None, **kwargs)
    calls: Session.request
  L286 Session.put(self, url, data=None, **kwargs)
    calls: Session.request
    called by: HTTPConnectionPool._put_conn
  L296 Session.patch(self, url, data=None, **kwargs)
    calls: Session.request
  [bridge] L246 Session.get(self, url, **kwargs)
    calls: Session.request
    called by: dispatch_hook, Session.request
[#3] requests/models.py  ◀ GOLD
  L463 Request.register_hook(self, event, hook)  ◀ GOLD
    called by: Request.__init__, HTTPDigestAuth.__call__, HTTPKerberosAuth.__call__  ◀ GOLD
  L48 Request.__init__(self, url=None, headers=dict(), files=None, method=None, data=dict(), params=dict(), auth=None, cookies=None, timeout=None, redirect=False, allow_redirects=False, proxies=None, hooks=None, config=None, prefetch=True, _poolmanager=None, verify=None, session=None, cert=None)  ◀ GOLD
    calls: Request.register_hook, RequestsCookieJar.items, get  ◀ GOLD
  L468 Request.deregister_hook(self, event, hook)  ◀ GOLD
    called by: HTTPKerberosAuth.deregister  ◀ GOLD
  L479 Request.send(self, anyway=False, prefetch=None)  ◀ GOLD
    calls: dispatch_hook, HTTPConnectionPool.urlopen  ◀ GOLD
    called by: Session.request  ◀ GOLD
  L672 Response.__init__(self)  ◀ GOLD
  L182 Request._build_response(self, resp)  ◀ GOLD
    calls: Request.send, requote_uri  ◀ GOLD
    called by: Request.send  ◀ GOLD
  L321 Request._encode_params(data)  ◀ GOLD
    calls: to_key_val_list  ◀ GOLD
    called by: Request.send  ◀ GOLD
  L345 Request._encode_files(self, files)  ◀ GOLD
    calls: to_key_val_list, HTTPResponse.read  ◀ GOLD
    called by: Request.send  ◀ GOLD
  L783 Response.content(self)  ◀ GOLD
    calls: Response.iter_content  ◀ GOLD
  L730 Response.iter_content(self, chunk_size=1, decode_unicode=False)  ◀ GOLD
    calls: HTTPResponse.read  ◀ GOLD
    called by: Response.content  ◀ GOLD
[#4] requests/api.py
  L19 request(method, url, **kwargs)
    calls: Session.request, RequestMethods.request
    called by: post
  L90 post(url, data=None, **kwargs)
    calls: request
  L101 put(url, data=None, **kwargs)
    calls: request
    called by: HTTPConnectionPool._put_conn
  L112 patch(url, data=None, **kwargs)
    calls: request
  [bridge] L57 get(url, **kwargs)
    called by: dispatch_hook, Session.request, Request.__init__
[#5] requests/utils.py
  L166 parse_list_header(value)
    calls: unquote_header_value
  L197 parse_dict_header(value)
    calls: unquote_header_value
    called by: HTTPDigestAuth.handle_401
  L117 from_key_val_list(value)
    called by: Session.request, Session.__init__, merge_kwargs
  L140 to_key_val_list(value)
    calls: RequestsCookieJar.items
    called by: Request._encode_params, Request._encode_files
  L231 unquote_header_value(value, is_filename=False)
    called by: parse_list_header, parse_dict_header
  L493 requote_uri(uri)
    called by: Request._build_response
  L306 dict_from_cookiejar(cj)
    calls: RequestsCookieJar.items, RequestsCookieJar.values, OrderedDict.items
  L255 header_expand(headers)
    calls: RequestsCookieJar.items, OrderedDict.items
    called by: Session.request
[#6] requests/packages/urllib3/connectionpool.py
  L327 HTTPConnectionPool.urlopen(self, method, url, body=None, headers=None, retries=3, redirect=True, assert_same_host=True, timeout=_Default, pool_timeout=None, release_conn=None, **response_kw)
    calls: HTTPConnectionPool._put_conn, HTTPConnectionPool._get_conn
    called by: Request.send
  L235 HTTPConnectionPool._put_conn(self, conn)
    calls: Session.put, put
    called by: HTTPConnectionPool.urlopen
  L202 HTTPConnectionPool._get_conn(self, timeout=None)
    calls: is_connection_dropped, get
    called by: HTTPConnectionPool.urlopen
  [bridge] L263 HTTPConnectionPool._make_request(self, conn, method, url, timeout=_Default, **httplib_request_kw)
    calls: Session.request, request
    called by: HTTPConnectionPool.urlopen
[#7] requests/packages/oauthlib/oauth1/rfc5849/__init__.py
  L148 Client.sign(self, uri, http_method=u'GET', body=None, headers=None)
    calls: Client._render, get
    called by: OAuth1.__call__
  L591 Server.validate_realm(self, client_key, access_token, uri=None, required_realm=None)
    called by: Server.verify_request
  L114 Client._render(self, request, formencode=False)
    calls: prepare_headers
    called by: Client.sign, Client.get_oauth_signature
  L615 Server.verify_request(self, uri, http_method=u'GET', body=None, headers=None, require_resource_owner=True, require_verifier=False, require_realm=False, required_realm=None)
    calls: Server.validate_realm, Server.get_request_token_secret, Server.validate_redirect_uri
  L404 Server.get_request_token_secret(self, client_key, request_token)
    called by: Server.verify_request
  L565 Server.validate_redirect_uri(self, client_key, redirect_uri)
    called by: Server.verify_request
  L508 Server.validate_request_token(self, client_key, request_token)
    called by: Server.verify_request
  L548 Server.validate_timestamp_and_nonce(self, client_key, timestamp, nonce, request_token=None, access_token=None)
    called by: Server.verify_request
  L414 Server.get_access_token_secret(self, client_key, access_token)
    called by: Server.verify_request
  L489 Server.validate_client_key(self, client_key)
    called by: Server.verify_request
  L528 Server.validate_access_token(self, client_key, access_token)
    called by: Server.verify_request
  L582 Server.validate_requested_realm(self, client_key, realm)
    called by: Server.verify_request
  L604 Server.validate_verifier(self, client_key, request_token, verifier)
    called by: Server.verify_request
  L378 Server.get_client_secret(self, client_key)
    called by: Server.verify_request
  L444 Server.get_rsa_key(self, client_key)
    called by: Server.verify_request
  [bridge] L57 Client.get_oauth_signature(self, request)
    calls: Client._render, collect_parameters
    called by: Client.sign
[#8] requests/auth.py
  L72 OAuth1.__call__(self, r)
    calls: Client.sign, extract_params, get
  L254 HTTPDigestAuth.__call__(self, r)
    calls: Request.register_hook
  L380 HTTPKerberosAuth.__call__(self, r)
    calls: Request.register_hook
  L229 HTTPDigestAuth.handle_401(self, r)
    calls: Request.send, parse_dict_header, get
  L48 AuthBase.__call__(self, r)
  L376 HTTPKerberosAuth.deregister(self, r)
    calls: Request.deregister_hook
[#9] requests/packages/urllib3/request.py
  L82 RequestMethods.request_encode_body(self, method, url, fields=None, headers=None, encode_multipart=True, multipart_boundary=None, **urlopen_kw)
    calls: encode_multipart_formdata, OrderedDict.update
    called by: RequestMethods.request
  L51 RequestMethods.request(self, method, url, fields=None, headers=None, **urlopen_kw)
    calls: RequestMethods.request_encode_body
    called by: request, HTTPConnectionPool._make_request
[#10] requests/packages/oauthlib/oauth2/draft25/parameters.py
  L95 parse_authorization_code_response(uri, state=None)
    calls: get, RequestsCookieJar.get
    called by: WebApplicationClient.parse_request_uri_response
  L139 parse_implicit_response(uri, state=None, scope=None)
    calls: get, RequestsCookieJar.get
    called by: UserAgentClient.parse_request_uri_response
  L181 parse_token_response(body, scope=None)
  L66 prepare_token_request(grant_type, body=u'', **kwargs)
    called by: WebApplicationClient.prepare_request_body
[#11] requests/packages/oauthlib/oauth1/rfc5849/signature.py
  L170 collect_parameters(uri_query='', body=[], headers=None, exclude_oauth_signature=True)
    calls: RequestsCookieJar.items, extract_params, get
  L98 normalize_base_string_uri(uri)
    called by: Client.get_oauth_signature
  L469 sign_plaintext(client_secret, resource_owner_secret)
    called by: Client.get_oauth_signature
  L391 sign_hmac_sha1(base_string, client_secret, resource_owner_secret)
    called by: Client.get_oauth_signature
[#12] requests/packages/oauthlib/oauth2/draft25/__init__.py
  L228 WebApplicationClient.parse_request_uri_response(self, uri, state=None)
    calls: parse_authorization_code_response
  L334 UserAgentClient.parse_request_uri_response(self, uri, state=None, scope=None)
    calls: parse_implicit_response
  L204 WebApplicationClient.prepare_request_body(self, code, body=u'', redirect_uri=None, **kwargs)
    calls: prepare_token_request
  L39 Client.add_token(self, uri, http_method=u'GET', body=None, headers=None, token_placement=AUTH_HEADER)
[#13] requests/packages/urllib3/_collections.py
  L81 RecentlyUsedContainer.clear(self)
    calls: RequestsCookieJar.values
[#14] requests/cookies.py
  L192 RequestsCookieJar.items(self)
    called by: Session.request, Request.__init__, Session.__init__
  L217 RequestsCookieJar.multiple_domains(self)
  L60 MockRequest.add_header(self, key, val)
  L92 extract_cookies_to_jar(jar, request, response)
    called by: Request._build_response
  L184 RequestsCookieJar.values(self)
    called by: RecentlyUsedContainer.clear, dict_from_cookiejar
  L266 RequestsCookieJar._find_no_duplicates(self, name, domain=None, path=None)
    called by: RequestsCookieJar.get
  L302 create_cookie(name, value, **kwargs)
    calls: OrderedDict.update
    called by: RequestsCookieJar.set, cookiejar_from_dict
  L176 RequestsCookieJar.keys(self)
    called by: OrderedDict.update
  L201 RequestsCookieJar.list_domains(self)
  L209 RequestsCookieJar.list_paths(self)
  L227 RequestsCookieJar.get_dict(self, domain=None, path=None)
  L160 RequestsCookieJar.set(self, name, value, **kwargs)
    calls: create_cookie, get, RequestsCookieJar.get
  [bridge] L151 RequestsCookieJar.get(self, name, default=None, domain=None, path=None)
    called by: dispatch_hook, Session.request, Request.__init__
  [bridge] L362 cookiejar_from_dict(cookie_dict, cookiejar=None)
    called by: Session.request, Request.__init__, Session.__init__
[#15] requests/packages/urllib3/response.py
  L112 HTTPResponse.read(self, amt=None, decode_content=None, cache_content=False)
    calls: get
    called by: Request._encode_files, Response.iter_content
[#16] requests/safe_mode.py
  L20 catch_exceptions_if_in_safe_mode(function)
    calls: get, RequestsCookieJar.get, Session.get
[#17] requests/packages/urllib3/poolmanager.py
  L102 PoolManager.urlopen(self, method, url, redirect=True, **kw)
    calls: HTTPConnectionPool.urlopen, parse_url
    called by: Request.send
[#18] requests/packages/chardet2/jpcntx.py
  L134 JapaneseContextAnalysis.feed(self, aBuf, aLen)
[#19] requests/packages/urllib3/filepost.py
  L42 encode_multipart_formdata(fields, boundary=None)
    called by: RequestMethods.request_encode_body, Request._encode_files
[#20] requests/packages/chardet/hebrewprober.py
  L188 HebrewProber.feed(self, aBuf)
    calls: HebrewProber.is_non_final [requests/packages/chardet/hebrewprober.py]
  L175 HebrewProber.is_non_final(self, c)
    called by: HebrewProber.feed [requests/packages/chardet/hebrewprober.py]
[#21] requests/packages/chardet2/hebrewprober.py
  L188 HebrewProber.feed(self, aBuf)
    calls: HebrewProber.is_non_final [requests/packages/chardet2/hebrewprober.py]
  L175 HebrewProber.is_non_final(self, c)
    called by: HebrewProber.feed [requests/packages/chardet2/hebrewprober.py]
[#22] requests/packages/oauthlib/oauth1/rfc5849/parameters.py
  L90 _append_params(oauth_params, params)
  L21 prepare_headers(oauth_params, headers=None, realm=None)
    calls: OrderedDict.update
    called by: Client._render
[#23] requests/packages/urllib3/util.py
  L223 is_connection_dropped(conn)
    called by: HTTPConnectionPool._get_conn
  L84 parse_url(url)
    called by: PoolManager.urlopen
[#24] requests/packages/oauthlib/common.py
  L102 extract_params(raw)
    calls: RequestsCookieJar.items
    called by: OAuth1.__call__, collect_parameters
  L72 urldecode(query)
    called by: extract_params
  L158 generate_token(length=30, chars=UNICODE_ASCII_CHARACTER_SET)
[#25] requests/packages/oauthlib/oauth1/rfc5849/utils.py
  L20 filter_params(target)
[#26] requests/packages/urllib3/__init__.py
  L40 add_stderr_logger(level=logging.DEBUG)
[#27] requests/packages/chardet2/chardistribution.py
  L85 CharDistributionAnalysis.get_order(self, aBuf)
[#28] requests/packages/oauthlib/oauth2/draft25/tokens.py
  L21 prepare_mac_header(token, uri, key, http_method, nonce=None, headers=None, body=None, ext=u'', hash_algorithm=u'hmac-sha-1')
[#29] requests/structures.py
  [bridge] L44 CaseInsensitiveDict.get(self, key, default=None)
    called by: dispatch_hook, Session.request, Request.__init__
  [bridge] L66 LookupDict.get(self, key, default=None)
    called by: dispatch_hook, Session.request, Request.__init__
[#30] requests/packages/urllib3/packages/ordered_dict.py
  [bridge] L125 OrderedDict.items(self)
    called by: Session.request, Request.__init__, Session.__init__
  [bridge] L143 OrderedDict.update(*args, **kwds)
    called by: Request.send, RequestMethods.request_encode_body, merge_kwargs
```

## Pure 10k model response

```text
REASONING: The issue describes a problem with the `Request` class in the `requests` library where the `hooks` argument is not correctly handled when it contains lists of functions. Specifically, the `dispatch_hook` method in the `requests/hooks.py` file needs to be modified to accept lists as values for the `hooks` argument.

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
    calls: get
    called by: Session.request, Request.send
requests/sessions.py
  L121 Session.request(self, method, url, params=None, data=None, headers=None, cookies=None, files=None, auth=None, timeout=None, allow_redirects=True, proxies=None, hooks=None, return_response=True, config=None, prefetch=None, verify=None, cert=None)
    calls: dispatch_hook, Request.send
    called by: request
  L63 Session.__init__(self, headers=None, cookies=None, auth=None, timeout=None, proxies=None, hooks=None, params=None, config=None, prefetch=True, verify=True, cert=None)
    calls: from_key_val_list, RequestsCookieJar.items, OrderedDict.items
  L22 merge_kwargs(local_kwarg, default_kwarg)
    calls: from_key_val_list, RequestsCookieJar.items
    called by: Session.request
  L276 Session.post(self, url, data=None, **kwargs)
    calls: Session.request
  L286 Session.put(self, url, data=None, **kwargs)
    calls: Session.request
    called by: HTTPConnectionPool._put_conn
  L296 Session.patch(self, url, data=None, **kwargs)
    calls: Session.request
  [bridge] L246 Session.get(self, url, **kwargs)
    calls: Session.request
    called by: dispatch_hook, Session.request
requests/models.py
  L463 Request.register_hook(self, event, hook)
    called by: Request.__init__, HTTPDigestAuth.__call__, HTTPKerberosAuth.__call__
  L48 Request.__init__(self, url=None, headers=dict(), files=None, method=None, data=dict(), params=dict(), auth=None, cookies=None, timeout=None, redirect=False, allow_redirects=False, proxies=None, hooks=None, config=None, prefetch=True, _poolmanager=None, verify=None, session=None, cert=None)
    calls: Request.register_hook, RequestsCookieJar.items, get
  L468 Request.deregister_hook(self, event, hook)
    called by: HTTPKerberosAuth.deregister
  L479 Request.send(self, anyway=False, prefetch=None)
    calls: dispatch_hook, HTTPConnectionPool.urlopen
    called by: Session.request
  L672 Response.__init__(self)
  L182 Request._build_response(self, resp)
    calls: Request.send, requote_uri
    called by: Request.send
  L321 Request._encode_params(data)
    calls: to_key_val_list
    called by: Request.send
  L345 Request._encode_files(self, files)
    calls: to_key_val_list, HTTPResponse.read
    called by: Request.send
  L783 Response.content(self)
    calls: Response.iter_content
  L730 Response.iter_content(self, chunk_size=1, decode_unicode=False)
    calls: HTTPResponse.read
    called by: Response.content
requests/api.py
  L19 request(method, url, **kwargs)
    calls: Session.request, RequestMethods.request
    called by: post
  L90 post(url, data=None, **kwargs)
    calls: request
  L101 put(url, data=None, **kwargs)
    calls: request
    called by: HTTPConnectionPool._put_conn
  L112 patch(url, data=None, **kwargs)
    calls: request
  [bridge] L57 get(url, **kwargs)
    called by: dispatch_hook, Session.request, Request.__init__
requests/utils.py
  L166 parse_list_header(value)
    calls: unquote_header_value
  L197 parse_dict_header(value)
    calls: unquote_header_value
    called by: HTTPDigestAuth.handle_401
  L117 from_key_val_list(value)
    called by: Session.request, Session.__init__, merge_kwargs
  L140 to_key_val_list(value)
    calls: RequestsCookieJar.items
    called by: Request._encode_params, Request._encode_files
  L231 unquote_header_value(value, is_filename=False)
    called by: parse_list_header, parse_dict_header
  L493 requote_uri(uri)
    called by: Request._build_response
  L306 dict_from_cookiejar(cj)
    calls: RequestsCookieJar.items, RequestsCookieJar.values, OrderedDict.items
  L255 header_expand(headers)
    calls: RequestsCookieJar.items, OrderedDict.items
    called by: Session.request
requests/packages/urllib3/connectionpool.py
  L327 HTTPConnectionPool.urlopen(self, method, url, body=None, headers=None, retries=3, redirect=True, assert_same_host=True, timeout=_Default, pool_timeout=None, release_conn=None, **response_kw)
    calls: HTTPConnectionPool._put_conn, HTTPConnectionPool._get_conn
    called by: Request.send
  L235 HTTPConnectionPool._put_conn(self, conn)
    calls: Session.put, put
    called by: HTTPConnectionPool.urlopen
  L202 HTTPConnectionPool._get_conn(self, timeout=None)
    calls: is_connection_dropped, get
    called by: HTTPConnectionPool.urlopen
  [bridge] L263 HTTPConnectionPool._make_request(self, conn, method, url, timeout=_Default, **httplib_request_kw)
    calls: Session.request, request
    called by: HTTPConnectionPool.urlopen
requests/packages/oauthlib/oauth1/rfc5849/__init__.py
  L148 Client.sign(self, uri, http_method=u'GET', body=None, headers=None)
    calls: Client._render, get
    called by: OAuth1.__call__
  L591 Server.validate_realm(self, client_key, access_token, uri=None, required_realm=None)
    called by: Server.verify_request
  L114 Client._render(self, request, formencode=False)
    calls: prepare_headers
    called by: Client.sign, Client.get_oauth_signature
  L615 Server.verify_request(self, uri, http_method=u'GET', body=None, headers=None, require_resource_owner=True, require_verifier=False, require_realm=False, required_realm=None)
    calls: Server.validate_realm, Server.get_request_token_secret, Server.validate_redirect_uri
  L404 Server.get_request_token_secret(self, client_key, request_token)
    called by: Server.verify_request
  L565 Server.validate_redirect_uri(self, client_key, redirect_uri)
    called by: Server.verify_request
  L508 Server.validate_request_token(self, client_key, request_token)
    called by: Server.verify_request
  L548 Server.validate_timestamp_and_nonce(self, client_key, timestamp, nonce, request_token=None, access_token=None)
    called by: Server.verify_request
  L414 Server.get_access_token_secret(self, client_key, access_token)
    called by: Server.verify_request
  L489 Server.validate_client_key(self, client_key)
    called by: Server.verify_request
  L528 Server.validate_access_token(self, client_key, access_token)
    called by: Server.verify_request
  L582 Server.validate_requested_realm(self, client_key, realm)
    called by: Server.verify_request
  L604 Server.validate_verifier(self, client_key, request_token, verifier)
    called by: Server.verify_request
  L378 Server.get_client_secret(self, client_key)
    called by: Server.verify_request
  L444 Server.get_rsa_key(self, client_key)
    called by: Server.verify_request
  [bridge] L57 Client.get_oauth_signature(self, request)
    calls: Client._render, collect_parameters
    called by: Client.sign
requests/auth.py
  L72 OAuth1.__call__(self, r)
    calls: Client.sign, extract_params, get
  L254 HTTPDigestAuth.__call__(self, r)
    calls: Request.register_hook
  L380 HTTPKerberosAuth.__call__(self, r)
    calls: Request.register_hook
  L229 HTTPDigestAuth.handle_401(self, r)
    calls: Request.send, parse_dict_header, get
  L48 AuthBase.__call__(self, r)
  L376 HTTPKerberosAuth.deregister(self, r)
    calls: Request.deregister_hook
requests/packages/urllib3/request.py
  L82 RequestMethods.request_encode_body(self, method, url, fields=None, headers=None, encode_multipart=True, multipart_boundary=None, **urlopen_kw)
    calls: encode_multipart_formdata, OrderedDict.update
    called by: RequestMethods.request
  L51 RequestMethods.request(self, method, url, fields=None, headers=None, **urlopen_kw)
    calls: RequestMethods.request_encode_body
    called by: request, HTTPConnectionPool._make_request
requests/packages/oauthlib/oauth2/draft25/parameters.py
  L95 parse_authorization_code_response(uri, state=None)
    calls: get, RequestsCookieJar.get
    called by: WebApplicationClient.parse_request_uri_response
  L139 parse_implicit_response(uri, state=None, scope=None)
    calls: get, RequestsCookieJar.get
    called by: UserAgentClient.parse_request_uri_response
  L181 parse_token_response(body, scope=None)
  L66 prepare_token_request(grant_type, body=u'', **kwargs)
    called by: WebApplicationClient.prepare_request_body
requests/packages/oauthlib/oauth1/rfc5849/signature.py
  L170 collect_parameters(uri_query='', body=[], headers=None, exclude_oauth_signature=True)
    calls: RequestsCookieJar.items, extract_params, get
  L98 normalize_base_string_uri(uri)
    called by: Client.get_oauth_signature
  L469 sign_plaintext(client_secret, resource_owner_secret)
    called by: Client.get_oauth_signature
  L391 sign_hmac_sha1(base_string, client_secret, resource_owner_secret)
    called by: Client.get_oauth_signature
requests/packages/oauthlib/oauth2/draft25/__init__.py
  L228 WebApplicationClient.parse_request_uri_response(self, uri, state=None)
    calls: parse_authorization_code_response
  L334 UserAgentClient.parse_request_uri_response(self, uri, state=None, scope=None)
    calls: parse_implicit_response
  L204 WebApplicationClient.prepare_request_body(self, code, body=u'', redirect_uri=None, **kwargs)
    calls: prepare_token_request
  L39 Client.add_token(self, uri, http_method=u'GET', body=None, headers=None, token_placement=AUTH_HEADER)
requests/packages/urllib3/_collections.py
  L81 RecentlyUsedContainer.clear(self)
    calls: RequestsCookieJar.values
requests/cookies.py
  L192 RequestsCookieJar.items(self)
    called by: Session.request, Request.__init__, Session.__init__
  L217 RequestsCookieJar.multiple_domains(self)
  L60 MockRequest.add_header(self, key, val)
  L92 extract_cookies_to_jar(jar, request, response)
    called by: Request._build_response
  L184 RequestsCookieJar.values(self)
    called by: RecentlyUsedContainer.clear, dict_from_cookiejar
  L266 RequestsCookieJar._find_no_duplicates(self, name, domain=None, path=None)
    called by: RequestsCookieJar.get
  L302 create_cookie(name, value, **kwargs)
    calls: OrderedDict.update
    called by: RequestsCookieJar.set, cookiejar_from_dict
  L176 RequestsCookieJar.keys(self)
    called by: OrderedDict.update
  L201 RequestsCookieJar.list_domains(self)
  L209 RequestsCookieJar.list_paths(self)
  L227 RequestsCookieJar.get_dict(self, domain=None, path=None)
  L160 RequestsCookieJar.set(self, name, value, **kwargs)
    calls: create_cookie, get, RequestsCookieJar.get
  [bridge] L151 RequestsCookieJar.get(self, name, default=None, domain=None, path=None)
    called by: dispatch_hook, Session.request, Request.__init__
  [bridge] L362 cookiejar_from_dict(cookie_dict, cookiejar=None)
    called by: Session.request, Request.__init__, Session.__init__
requests/packages/urllib3/response.py
  L112 HTTPResponse.read(self, amt=None, decode_content=None, cache_content=False)
    calls: get
    called by: Request._encode_files, Response.iter_content
requests/safe_mode.py
  L20 catch_exceptions_if_in_safe_mode(function)
    calls: get, RequestsCookieJar.get, Session.get
requests/packages/urllib3/poolmanager.py
  L102 PoolManager.urlopen(self, method, url, redirect=True, **kw)
    calls: HTTPConnectionPool.urlopen, parse_url
    called by: Request.send
requests/packages/chardet2/jpcntx.py
  L134 JapaneseContextAnalysis.feed(self, aBuf, aLen)
requests/packages/urllib3/filepost.py
  L42 encode_multipart_formdata(fields, boundary=None)
    called by: RequestMethods.request_encode_body, Request._encode_files
requests/packages/chardet/hebrewprober.py
  L188 HebrewProber.feed(self, aBuf)
    calls: HebrewProber.is_non_final [requests/packages/chardet/hebrewprober.py]
  L175 HebrewProber.is_non_final(self, c)
    called by: HebrewProber.feed [requests/packages/chardet/hebrewprober.py]
requests/packages/chardet2/hebrewprober.py
  L188 HebrewProber.feed(self, aBuf)
    calls: HebrewProber.is_non_final [requests/packages/chardet2/hebrewprober.py]
  L175 HebrewProber.is_non_final(self, c)
    called by: HebrewProber.feed [requests/packages/chardet2/hebrewprober.py]
requests/packages/oauthlib/oauth1/rfc5849/parameters.py
  L90 _append_params(oauth_params, params)
  L21 prepare_headers(oauth_params, headers=None, realm=None)
    calls: OrderedDict.update
    called by: Client._render
requests/packages/urllib3/util.py
  L223 is_connection_dropped(conn)
    called by: HTTPConnectionPool._get_conn
  L84 parse_url(url)
    called by: PoolManager.urlopen
requests/packages/oauthlib/common.py
  L102 extract_params(raw)
    calls: RequestsCookieJar.items
    called by: OAuth1.__call__, collect_parameters
  L72 urldecode(query)
    called by: extract_params
  L158 generate_token(length=30, chars=UNICODE_ASCII_CHARACTER_SET)
requests/packages/oauthlib/oauth1/rfc5849/utils.py
  L20 filter_params(target)
requests/packages/urllib3/__init__.py
  L40 add_stderr_logger(level=logging.DEBUG)
requests/packages/chardet2/chardistribution.py
  L85 CharDistributionAnalysis.get_order(self, aBuf)
requests/packages/oauthlib/oauth2/draft25/tokens.py
  L21 prepare_mac_header(token, uri, key, http_method, nonce=None, headers=None, body=None, ext=u'', hash_algorithm=u'hmac-sha-1')
requests/structures.py
  [bridge] L44 CaseInsensitiveDict.get(self, key, default=None)
    called by: dispatch_hook, Session.request, Request.__init__
  [bridge] L66 LookupDict.get(self, key, default=None)
    called by: dispatch_hook, Session.request, Request.__init__
requests/packages/urllib3/packages/ordered_dict.py
  [bridge] L125 OrderedDict.items(self)
    called by: Session.request, Request.__init__, Session.__init__
  [bridge] L143 OrderedDict.update(*args, **kwds)
    called by: Request.send, RequestMethods.request_encode_body, merge_kwargs
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
