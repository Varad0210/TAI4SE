# psf__requests-1963 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `requests/sessions.py` |
| Gold in BM25 view | ✅ #1 of 25 files |
| View tokens | 3108 |
| SWE-agent hit@1 (`path_compatible`) | 3/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `requests/sessions.py` |
| SWE-agent `none` | ✅ | submitted | 6 | `requests/sessions.py` |
| SWE-agent `mask` | ✅ | submitted | 5 | `requests/sessions.py` |
| SWE-agent `custom` | ✅ | submitted | 5 | `requests/sessions.py` |

## Issue

````text
`Session.resolve_redirects` copies the original request for all subsequent requests, can cause incorrect method selection
Consider the following redirection chain:

```
POST /do_something HTTP/1.1
Host: server.example.com
...

HTTP/1.1 303 See Other
Location: /new_thing_1513

GET /new_thing_1513
Host: server.example.com
...

HTTP/1.1 307 Temporary Redirect
Location: //failover.example.com/new_thing_1513
```

The intermediate 303 See Other has caused the POST to be converted to
a GET.  The subsequent 307 should preserve the GET.  However, because
`Session.resolve_redirects` starts each iteration by copying the _original_
request object, Requests will issue a POST!


````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] requests/sessions.py  ◀ GOLD
  L84 SessionRedirectMixin.resolve_redirects(self, resp, req, stream=False, timeout=None, verify=True, cert=None, proxies=None)  ◀ GOLD
    calls: Session.send, get_netrc_auth  ◀ GOLD
    called by: Session.send  ◀ GOLD
  L205 Session.__init__(self)  ◀ GOLD
  L427 Session.post(self, url, data=None, **kwargs)  ◀ GOLD
    calls: Session.request  ◀ GOLD
  L466 Session.send(self, request, **kwargs)  ◀ GOLD
    calls: SessionRedirectMixin.resolve_redirects, Session.get  ◀ GOLD
    called by: SessionRedirectMixin.resolve_redirects  ◀ GOLD
  L397 Session.get(self, url, **kwargs)  ◀ GOLD
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen, Session.send  ◀ GOLD
  L301 Session.request(self, method, url, params=None, data=None, headers=None, cookies=None, files=None, auth=None, timeout=None, allow_redirects=True, proxies=None, hooks=None, stream=None, verify=None, cert=None)  ◀ GOLD
    calls: Session.send  ◀ GOLD
    called by: request, Session.post  ◀ GOLD
  L407 Session.options(self, url, **kwargs)  ◀ GOLD
    calls: Session.request, OrderedDict.setdefault  ◀ GOLD
  L417 Session.head(self, url, **kwargs)  ◀ GOLD
    calls: Session.request, OrderedDict.setdefault  ◀ GOLD
  L437 Session.put(self, url, data=None, **kwargs)  ◀ GOLD
    calls: Session.request  ◀ GOLD
    called by: HTTPConnectionPool._put_conn, HTTPConnectionPool.__init__  ◀ GOLD
  L447 Session.patch(self, url, data=None, **kwargs)  ◀ GOLD
    calls: Session.request  ◀ GOLD
  L457 Session.delete(self, url, **kwargs)  ◀ GOLD
    calls: Session.request  ◀ GOLD
  L67 merge_hooks(request_hooks, session_hooks, dict_class=OrderedDict)  ◀ GOLD
    calls: Session.get, get  ◀ GOLD
    called by: Session.prepare_request  ◀ GOLD
  L262 Session.prepare_request(self, request)  ◀ GOLD
    calls: get_netrc_auth, merge_hooks  ◀ GOLD
    called by: Session.request  ◀ GOLD
  L34 merge_setting(request_setting, session_setting, dict_class=OrderedDict)  ◀ GOLD
    calls: OrderedDict.update  ◀ GOLD
    called by: Session.request, merge_hooks  ◀ GOLD
  L544 Session.close(self)  ◀ GOLD
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read  ◀ GOLD
[#2] requests/api.py
  L17 request(method, url, **kwargs)
    calls: Session.request
    called by: post, HTTPConnectionPool._make_request
  L80 post(url, data=None, **kwargs)
    calls: request
  L47 get(url, **kwargs)
    calls: request
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen
  L58 options(url, **kwargs)
    calls: request, OrderedDict.setdefault
  L69 head(url, **kwargs)
    calls: request, OrderedDict.setdefault
  L91 put(url, data=None, **kwargs)
    calls: request
    called by: HTTPConnectionPool._put_conn, HTTPConnectionPool.__init__
  L102 patch(url, data=None, **kwargs)
    calls: request
  L113 delete(url, **kwargs)
    calls: request
[#3] requests/packages/urllib3/connectionpool.py
  L382 HTTPConnectionPool.urlopen(self, method, url, body=None, headers=None, retries=3, redirect=True, assert_same_host=True, timeout=_Default, pool_timeout=None, release_conn=None, **response_kw)
    calls: Session.get, HTTPConnectionPool._make_request
    called by: PoolManager.urlopen
  L663 connection_from_url(url, **kw)
    called by: HTTPAdapter.get_connection
  L260 HTTPConnectionPool._make_request(self, conn, method, url, timeout=_Default, **httplib_request_kw)
    calls: request, Session.request
    called by: HTTPConnectionPool.urlopen
  L219 HTTPConnectionPool._put_conn(self, conn)
    calls: Session.put, put
    called by: HTTPConnectionPool.urlopen
  L136 HTTPConnectionPool.__init__(self, host, port=None, strict=False, timeout=Timeout.DEFAULT_TIMEOUT, maxsize=1, block=False, headers=None, _proxy=None, _proxy_headers=None)
    calls: Session.put, put, Timeout.from_float
  L165 HTTPConnectionPool._new_conn(self)
    called by: HTTPConnectionPool._get_conn
  L629 HTTPSConnectionPool._new_conn(self)
    overrides: HTTPConnectionPool._new_conn
  L363 HTTPConnectionPool.is_same_host(self, url)
    calls: Session.get, get
    called by: HTTPConnectionPool.urlopen
  L186 HTTPConnectionPool._get_conn(self, timeout=None)
    calls: Session.get, get
    called by: HTTPConnectionPool.urlopen
  [bridge] L347 HTTPConnectionPool.close(self)
    calls: Session.get, get
    called by: SessionRedirectMixin.resolve_redirects
[#4] requests/models.py
  L604 Response.is_redirect(self)
  L521 Response.__init__(self)
  L274 PreparedRequest.__init__(self)
  L703 Response.text(self)
  L324 PreparedRequest.prepare_url(self, url, params)
    calls: parse_url
  L615 Response.iter_content(self, chunk_size=1, decode_unicode=False)
    calls: HTTPResponse.read, HTTPResponse.stream
    called by: Response.iter_lines
  L740 Response.json(self, **kwargs)
    calls: guess_json_utf
  L653 Response.iter_lines(self, chunk_size=ITER_CHUNK_SIZE, decode_unicode=None)
    calls: Response.iter_content
  [bridge] L795 Response.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
[#5] requests/packages/urllib3/util.py
  L335 parse_url(url)
    called by: PoolManager.urlopen, ProxyManager.urlopen, PreparedRequest.prepare_url
  L180 Timeout.clone(self)
  L520 resolve_cert_reqs(candidate)
    called by: VerifiedHTTPSConnection.connect
  L611 ssl_wrap_socket(sock, keyfile=None, certfile=None, cert_reqs=None, ca_certs=None, server_hostname=None, ssl_version=None)
    called by: VerifiedHTTPSConnection.connect
  L165 Timeout.from_float(cls, timeout)
    called by: HTTPConnectionPool.__init__
  L428 make_headers(keep_alive=None, accept_encoding=None, user_agent=None, basic_auth=None, proxy_basic_auth=None)
[#6] requests/packages/urllib3/poolmanager.py
  L135 PoolManager.urlopen(self, method, url, redirect=True, **kw)
    calls: HTTPConnectionPool.urlopen, parse_url, Session.get
  L97 PoolManager.connection_from_host(self, host, port=None, scheme='http')
    calls: Session.get, get
    called by: PoolManager.urlopen
  L243 ProxyManager.urlopen(self, method, url, redirect=True, **kw)
    calls: HTTPConnectionPool.urlopen, parse_url, PoolManager.urlopen
  L71 PoolManager._new_pool(self, scheme, host, port)
    called by: PoolManager.connection_from_host
[#7] requests/utils.py
  L235 unquote_header_value(value, is_filename=False)
    called by: parse_dict_header, parse_list_header
  L68 get_netrc_auth(url)
    called by: SessionRedirectMixin.resolve_redirects, Session.prepare_request
  L432 dotted_netmask(mask)
    called by: address_in_network
  L469 get_environ_proxies(url)
    calls: Session.get, get
    called by: Session.request
  L419 address_in_network(ip, net)
    calls: dotted_netmask
    called by: get_environ_proxies
  L201 parse_dict_header(value)
    calls: unquote_header_value
    called by: HTTPDigestAuth.handle_401
  L170 parse_list_header(value)
    calls: unquote_header_value
  L596 guess_json_utf(data)
    called by: Response.json
  L114 guess_filename(obj)
  L121 from_key_val_list(value)
[#8] requests/cookies.py
  L114 extract_cookies_to_jar(jar, request, response)
    called by: SessionRedirectMixin.resolve_redirects, Session.send, HTTPDigestAuth.handle_401
  L176 RequestsCookieJar.get(self, name, default=None, domain=None, path=None)
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen, Session.send
  L131 get_cookie_header(jar, request)
    calls: Session.get, get, RequestsCookieJar.get
  L77 MockRequest.get_new_headers(self)
    called by: get_cookie_header
  L47 MockRequest.get_full_url(self)
    calls: Session.get, get, RequestsCookieJar.get
  [bridge] L294 RequestsCookieJar.update(self, other)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool.urlopen, RequestMethods.request_encode_body
[#9] requests/auth.py
  L149 HTTPDigestAuth.handle_401(self, r, **kwargs)
    calls: Session.send, Session.get, extract_cookies_to_jar
  L66 HTTPDigestAuth.build_digest_header(self, method, url)
    calls: Session.get, get
    called by: HTTPDigestAuth.handle_401
[#10] requests/packages/urllib3/contrib/ntlmpool.py
  L47 NTLMConnectionPool._new_conn(self)
    calls: request, Session.request
    overrides: HTTPSConnectionPool._new_conn
  L33 NTLMConnectionPool.__init__(self, user, pw, authurl, *args, **kwargs)
[#11] requests/packages/urllib3/response.py
  L104 HTTPResponse.get_redirect_location(self)
    calls: Session.get
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen
  L141 HTTPResponse.read(self, amt=None, decode_content=None, cache_content=False)
    calls: Session.get, get
    called by: NTLMConnectionPool._new_conn
  L219 HTTPResponse.stream(self, amt=2 ** 16, decode_content=None)
    calls: HTTPResponse.read
    called by: Response.iter_content
  L243 HTTPResponse.from_httplib(ResponseCls, r, **response_kw)
    calls: Session.get, get
    called by: HTTPConnectionPool.urlopen
  L298 HTTPResponse.fileno(self)
  [bridge] L283 HTTPResponse.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
[#12] requests/packages/chardet/chardistribution.py
  L103 CharDistributionAnalysis.get_order(self, aBuf)
  L222 EUCJPDistributionAnalysis.get_order(self, aBuf)
    overrides: CharDistributionAnalysis.get_order
  L118 EUCTWDistributionAnalysis.get_order(self, aBuf)
    overrides: CharDistributionAnalysis.get_order
  L137 EUCKRDistributionAnalysis.get_order(self, aBuf)
    overrides: CharDistributionAnalysis.get_order
  L156 GB2312DistributionAnalysis.get_order(self, aBuf)
    overrides: CharDistributionAnalysis.get_order
[#13] requests/adapters.py
  L158 HTTPAdapter.build_response(self, req, resp)
    calls: extract_cookies_to_jar
    called by: HTTPAdapter.send
  L234 HTTPAdapter.request_url(self, request, proxies)
    calls: Session.get, get
    called by: HTTPAdapter.send
  L258 HTTPAdapter.add_headers(self, request, **kwargs)
    called by: HTTPAdapter.send
  L121 HTTPAdapter.cert_verify(self, conn, url, verify, cert)
    called by: HTTPAdapter.send
  L272 HTTPAdapter.proxy_headers(self, proxy)
    called by: HTTPAdapter.get_connection
  L294 HTTPAdapter.send(self, request, stream=False, timeout=None, verify=True, cert=None, proxies=None)
    calls: HTTPConnectionPool.urlopen, PoolManager.urlopen
    called by: SessionRedirectMixin.resolve_redirects
  L194 HTTPAdapter.get_connection(self, url, proxies=None)
    calls: connection_from_url, Session.get, get
  L104 HTTPAdapter.init_poolmanager(self, connections, maxsize, block=DEFAULT_POOLBLOCK)
  [bridge] L44 BaseAdapter.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
  [bridge] L226 HTTPAdapter.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
[#14] requests/packages/urllib3/request.py
  L89 RequestMethods.request_encode_body(self, method, url, fields=None, headers=None, encode_multipart=True, multipart_boundary=None, **urlopen_kw)
    calls: OrderedDict.update, RequestsCookieJar.update
[#15] requests/packages/chardet/hebrewprober.py
  L193 HebrewProber.feed(self, aBuf)
    calls: HebrewProber.is_non_final
  L180 HebrewProber.is_non_final(self, c)
    called by: HebrewProber.feed
[#16] requests/packages/chardet/latin1prober.py
  L124 Latin1Prober.get_confidence(self)
[#17] requests/packages/urllib3/packages/ssl_match_hostname/_implementation.py
  L14 _dnsname_match(dn, hostname, max_wildcards=1)
[#18] requests/packages/urllib3/packages/ordered_dict.py
  L143 OrderedDict.update(*args, **kwds)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool.urlopen, RequestMethods.request_encode_body
  L45 OrderedDict.__setitem__(self, key, value, dict_setitem=dict.__setitem__)
  [bridge] L191 OrderedDict.setdefault(self, key, default=None)
    called by: Session.send, Session.get, Session.request
[#19] requests/packages/urllib3/fields.py
  L161 RequestField.make_multipart(self, content_disposition=None, content_type=None, content_location=None)
[#20] requests/packages/chardet/jpcntx.py
  L139 JapaneseContextAnalysis.feed(self, aBuf, aLen)
    calls: JapaneseContextAnalysis.get_order
  L176 JapaneseContextAnalysis.get_order(self, aBuf)
    called by: JapaneseContextAnalysis.feed
[#21] requests/packages/urllib3/connection.py
  L131 VerifiedHTTPSConnection.connect(self)
    calls: resolve_cert_reqs, ssl_wrap_socket
  L61 HTTPConnection._new_conn(self)
[#22] requests/packages/urllib3/exceptions.py
  L117 LocationParseError.__init__(self, location)
[#23] requests/structures.py
  [bridge] L127 LookupDict.get(self, key, default=None)
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen, Session.send
[#24] requests/packages/chardet/universaldetector.py
  [bridge] L134 UniversalDetector.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
[#25] requests/packages/urllib3/contrib/pyopenssl.py
  [bridge] L325 WrappedSocket.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
```

## Pure 10k model response

```text
REASONING: The issue involves the `Session.resolve_redirects` method not preserving the original request method when handling redirects. This is because the method copies the original request object for each redirect, which can lead to incorrect method selection if the original request was a POST but the redirect changes it to GET.

FILES:
requests/sessions.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
`Session.resolve_redirects` copies the original request for all subsequent requests, can cause incorrect method selection
Consider the following redirection chain:

```
POST /do_something HTTP/1.1
Host: server.example.com
...

HTTP/1.1 303 See Other
Location: /new_thing_1513

GET /new_thing_1513
Host: server.example.com
...

HTTP/1.1 307 Temporary Redirect
Location: //failover.example.com/new_thing_1513
```

The intermediate 303 See Other has caused the POST to be converted to
a GET.  The subsequent 307 should preserve the GET.  However, because
`Session.resolve_redirects` starts each iteration by copying the _original_
request object, Requests will issue a POST!


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
requests/sessions.py
  L84 SessionRedirectMixin.resolve_redirects(self, resp, req, stream=False, timeout=None, verify=True, cert=None, proxies=None)
    calls: Session.send, get_netrc_auth
    called by: Session.send
  L205 Session.__init__(self)
  L427 Session.post(self, url, data=None, **kwargs)
    calls: Session.request
  L466 Session.send(self, request, **kwargs)
    calls: SessionRedirectMixin.resolve_redirects, Session.get
    called by: SessionRedirectMixin.resolve_redirects
  L397 Session.get(self, url, **kwargs)
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen, Session.send
  L301 Session.request(self, method, url, params=None, data=None, headers=None, cookies=None, files=None, auth=None, timeout=None, allow_redirects=True, proxies=None, hooks=None, stream=None, verify=None, cert=None)
    calls: Session.send
    called by: request, Session.post
  L407 Session.options(self, url, **kwargs)
    calls: Session.request, OrderedDict.setdefault
  L417 Session.head(self, url, **kwargs)
    calls: Session.request, OrderedDict.setdefault
  L437 Session.put(self, url, data=None, **kwargs)
    calls: Session.request
    called by: HTTPConnectionPool._put_conn, HTTPConnectionPool.__init__
  L447 Session.patch(self, url, data=None, **kwargs)
    calls: Session.request
  L457 Session.delete(self, url, **kwargs)
    calls: Session.request
  L67 merge_hooks(request_hooks, session_hooks, dict_class=OrderedDict)
    calls: Session.get, get
    called by: Session.prepare_request
  L262 Session.prepare_request(self, request)
    calls: get_netrc_auth, merge_hooks
    called by: Session.request
  L34 merge_setting(request_setting, session_setting, dict_class=OrderedDict)
    calls: OrderedDict.update
    called by: Session.request, merge_hooks
  L544 Session.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
requests/api.py
  L17 request(method, url, **kwargs)
    calls: Session.request
    called by: post, HTTPConnectionPool._make_request
  L80 post(url, data=None, **kwargs)
    calls: request
  L47 get(url, **kwargs)
    calls: request
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen
  L58 options(url, **kwargs)
    calls: request, OrderedDict.setdefault
  L69 head(url, **kwargs)
    calls: request, OrderedDict.setdefault
  L91 put(url, data=None, **kwargs)
    calls: request
    called by: HTTPConnectionPool._put_conn, HTTPConnectionPool.__init__
  L102 patch(url, data=None, **kwargs)
    calls: request
  L113 delete(url, **kwargs)
    calls: request
requests/packages/urllib3/connectionpool.py
  L382 HTTPConnectionPool.urlopen(self, method, url, body=None, headers=None, retries=3, redirect=True, assert_same_host=True, timeout=_Default, pool_timeout=None, release_conn=None, **response_kw)
    calls: Session.get, HTTPConnectionPool._make_request
    called by: PoolManager.urlopen
  L663 connection_from_url(url, **kw)
    called by: HTTPAdapter.get_connection
  L260 HTTPConnectionPool._make_request(self, conn, method, url, timeout=_Default, **httplib_request_kw)
    calls: request, Session.request
    called by: HTTPConnectionPool.urlopen
  L219 HTTPConnectionPool._put_conn(self, conn)
    calls: Session.put, put
    called by: HTTPConnectionPool.urlopen
  L136 HTTPConnectionPool.__init__(self, host, port=None, strict=False, timeout=Timeout.DEFAULT_TIMEOUT, maxsize=1, block=False, headers=None, _proxy=None, _proxy_headers=None)
    calls: Session.put, put, Timeout.from_float
  L165 HTTPConnectionPool._new_conn(self)
    called by: HTTPConnectionPool._get_conn
  L629 HTTPSConnectionPool._new_conn(self)
    overrides: HTTPConnectionPool._new_conn
  L363 HTTPConnectionPool.is_same_host(self, url)
    calls: Session.get, get
    called by: HTTPConnectionPool.urlopen
  L186 HTTPConnectionPool._get_conn(self, timeout=None)
    calls: Session.get, get
    called by: HTTPConnectionPool.urlopen
  [bridge] L347 HTTPConnectionPool.close(self)
    calls: Session.get, get
    called by: SessionRedirectMixin.resolve_redirects
requests/models.py
  L604 Response.is_redirect(self)
  L521 Response.__init__(self)
  L274 PreparedRequest.__init__(self)
  L703 Response.text(self)
  L324 PreparedRequest.prepare_url(self, url, params)
    calls: parse_url
  L615 Response.iter_content(self, chunk_size=1, decode_unicode=False)
    calls: HTTPResponse.read, HTTPResponse.stream
    called by: Response.iter_lines
  L740 Response.json(self, **kwargs)
    calls: guess_json_utf
  L653 Response.iter_lines(self, chunk_size=ITER_CHUNK_SIZE, decode_unicode=None)
    calls: Response.iter_content
  [bridge] L795 Response.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
requests/packages/urllib3/util.py
  L335 parse_url(url)
    called by: PoolManager.urlopen, ProxyManager.urlopen, PreparedRequest.prepare_url
  L180 Timeout.clone(self)
  L520 resolve_cert_reqs(candidate)
    called by: VerifiedHTTPSConnection.connect
  L611 ssl_wrap_socket(sock, keyfile=None, certfile=None, cert_reqs=None, ca_certs=None, server_hostname=None, ssl_version=None)
    called by: VerifiedHTTPSConnection.connect
  L165 Timeout.from_float(cls, timeout)
    called by: HTTPConnectionPool.__init__
  L428 make_headers(keep_alive=None, accept_encoding=None, user_agent=None, basic_auth=None, proxy_basic_auth=None)
requests/packages/urllib3/poolmanager.py
  L135 PoolManager.urlopen(self, method, url, redirect=True, **kw)
    calls: HTTPConnectionPool.urlopen, parse_url, Session.get
  L97 PoolManager.connection_from_host(self, host, port=None, scheme='http')
    calls: Session.get, get
    called by: PoolManager.urlopen
  L243 ProxyManager.urlopen(self, method, url, redirect=True, **kw)
    calls: HTTPConnectionPool.urlopen, parse_url, PoolManager.urlopen
  L71 PoolManager._new_pool(self, scheme, host, port)
    called by: PoolManager.connection_from_host
requests/utils.py
  L235 unquote_header_value(value, is_filename=False)
    called by: parse_dict_header, parse_list_header
  L68 get_netrc_auth(url)
    called by: SessionRedirectMixin.resolve_redirects, Session.prepare_request
  L432 dotted_netmask(mask)
    called by: address_in_network
  L469 get_environ_proxies(url)
    calls: Session.get, get
    called by: Session.request
  L419 address_in_network(ip, net)
    calls: dotted_netmask
    called by: get_environ_proxies
  L201 parse_dict_header(value)
    calls: unquote_header_value
    called by: HTTPDigestAuth.handle_401
  L170 parse_list_header(value)
    calls: unquote_header_value
  L596 guess_json_utf(data)
    called by: Response.json
  L114 guess_filename(obj)
  L121 from_key_val_list(value)
requests/cookies.py
  L114 extract_cookies_to_jar(jar, request, response)
    called by: SessionRedirectMixin.resolve_redirects, Session.send, HTTPDigestAuth.handle_401
  L176 RequestsCookieJar.get(self, name, default=None, domain=None, path=None)
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen, Session.send
  L131 get_cookie_header(jar, request)
    calls: Session.get, get, RequestsCookieJar.get
  L77 MockRequest.get_new_headers(self)
    called by: get_cookie_header
  L47 MockRequest.get_full_url(self)
    calls: Session.get, get, RequestsCookieJar.get
  [bridge] L294 RequestsCookieJar.update(self, other)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool.urlopen, RequestMethods.request_encode_body
requests/auth.py
  L149 HTTPDigestAuth.handle_401(self, r, **kwargs)
    calls: Session.send, Session.get, extract_cookies_to_jar
  L66 HTTPDigestAuth.build_digest_header(self, method, url)
    calls: Session.get, get
    called by: HTTPDigestAuth.handle_401
requests/packages/urllib3/contrib/ntlmpool.py
  L47 NTLMConnectionPool._new_conn(self)
    calls: request, Session.request
    overrides: HTTPSConnectionPool._new_conn
  L33 NTLMConnectionPool.__init__(self, user, pw, authurl, *args, **kwargs)
requests/packages/urllib3/response.py
  L104 HTTPResponse.get_redirect_location(self)
    calls: Session.get
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen
  L141 HTTPResponse.read(self, amt=None, decode_content=None, cache_content=False)
    calls: Session.get, get
    called by: NTLMConnectionPool._new_conn
  L219 HTTPResponse.stream(self, amt=2 ** 16, decode_content=None)
    calls: HTTPResponse.read
    called by: Response.iter_content
  L243 HTTPResponse.from_httplib(ResponseCls, r, **response_kw)
    calls: Session.get, get
    called by: HTTPConnectionPool.urlopen
  L298 HTTPResponse.fileno(self)
  [bridge] L283 HTTPResponse.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
requests/packages/chardet/chardistribution.py
  L103 CharDistributionAnalysis.get_order(self, aBuf)
  L222 EUCJPDistributionAnalysis.get_order(self, aBuf)
    overrides: CharDistributionAnalysis.get_order
  L118 EUCTWDistributionAnalysis.get_order(self, aBuf)
    overrides: CharDistributionAnalysis.get_order
  L137 EUCKRDistributionAnalysis.get_order(self, aBuf)
    overrides: CharDistributionAnalysis.get_order
  L156 GB2312DistributionAnalysis.get_order(self, aBuf)
    overrides: CharDistributionAnalysis.get_order
requests/adapters.py
  L158 HTTPAdapter.build_response(self, req, resp)
    calls: extract_cookies_to_jar
    called by: HTTPAdapter.send
  L234 HTTPAdapter.request_url(self, request, proxies)
    calls: Session.get, get
    called by: HTTPAdapter.send
  L258 HTTPAdapter.add_headers(self, request, **kwargs)
    called by: HTTPAdapter.send
  L121 HTTPAdapter.cert_verify(self, conn, url, verify, cert)
    called by: HTTPAdapter.send
  L272 HTTPAdapter.proxy_headers(self, proxy)
    called by: HTTPAdapter.get_connection
  L294 HTTPAdapter.send(self, request, stream=False, timeout=None, verify=True, cert=None, proxies=None)
    calls: HTTPConnectionPool.urlopen, PoolManager.urlopen
    called by: SessionRedirectMixin.resolve_redirects
  L194 HTTPAdapter.get_connection(self, url, proxies=None)
    calls: connection_from_url, Session.get, get
  L104 HTTPAdapter.init_poolmanager(self, connections, maxsize, block=DEFAULT_POOLBLOCK)
  [bridge] L44 BaseAdapter.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
  [bridge] L226 HTTPAdapter.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
requests/packages/urllib3/request.py
  L89 RequestMethods.request_encode_body(self, method, url, fields=None, headers=None, encode_multipart=True, multipart_boundary=None, **urlopen_kw)
    calls: OrderedDict.update, RequestsCookieJar.update
requests/packages/chardet/hebrewprober.py
  L193 HebrewProber.feed(self, aBuf)
    calls: HebrewProber.is_non_final
  L180 HebrewProber.is_non_final(self, c)
    called by: HebrewProber.feed
requests/packages/chardet/latin1prober.py
  L124 Latin1Prober.get_confidence(self)
requests/packages/urllib3/packages/ssl_match_hostname/_implementation.py
  L14 _dnsname_match(dn, hostname, max_wildcards=1)
requests/packages/urllib3/packages/ordered_dict.py
  L143 OrderedDict.update(*args, **kwds)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool.urlopen, RequestMethods.request_encode_body
  L45 OrderedDict.__setitem__(self, key, value, dict_setitem=dict.__setitem__)
  [bridge] L191 OrderedDict.setdefault(self, key, default=None)
    called by: Session.send, Session.get, Session.request
requests/packages/urllib3/fields.py
  L161 RequestField.make_multipart(self, content_disposition=None, content_type=None, content_location=None)
requests/packages/chardet/jpcntx.py
  L139 JapaneseContextAnalysis.feed(self, aBuf, aLen)
    calls: JapaneseContextAnalysis.get_order
  L176 JapaneseContextAnalysis.get_order(self, aBuf)
    called by: JapaneseContextAnalysis.feed
requests/packages/urllib3/connection.py
  L131 VerifiedHTTPSConnection.connect(self)
    calls: resolve_cert_reqs, ssl_wrap_socket
  L61 HTTPConnection._new_conn(self)
requests/packages/urllib3/exceptions.py
  L117 LocationParseError.__init__(self, location)
requests/structures.py
  [bridge] L127 LookupDict.get(self, key, default=None)
    called by: HTTPConnectionPool.urlopen, PoolManager.urlopen, Session.send
requests/packages/chardet/universaldetector.py
  [bridge] L134 UniversalDetector.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
requests/packages/urllib3/contrib/pyopenssl.py
  [bridge] L325 WrappedSocket.close(self)
    called by: SessionRedirectMixin.resolve_redirects, HTTPConnectionPool._put_conn, HTTPResponse.read
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
