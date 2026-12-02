# sphinx-doc__sphinx-10325 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `sphinx/ext/autodoc/__init__.py` |
| Gold in BM25 view | ✅ #1 of 33 files |
| View tokens | 2816 |
| SWE-agent hit@1 (`path_compatible`) | 2/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `sphinx/ext/autodoc/__init__.py` |
| SWE-agent `none` | ✅ | submitted | 5 | `sphinx/ext/autodoc/__init__.py` |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ✅ | submitted | 28 | `sphinx/ext/autodoc/__init__.py` |

## Issue

```text
inherited-members should support more than one class
**Is your feature request related to a problem? Please describe.**
I have two situations:
- A class inherits from multiple other classes. I want to document members from some of the base classes but ignore some of the base classes
- A module contains several class definitions that inherit from different classes that should all be ignored (e.g., classes that inherit from list or set or tuple). I want to ignore members from list, set, and tuple while documenting all other inherited members in classes in the module.

**Describe the solution you'd like**
The :inherited-members: option to automodule should accept a list of classes. If any of these classes are encountered as base classes when instantiating autoclass documentation, they should be ignored.

**Describe alternatives you've considered**
The alternative is to not use automodule, but instead manually enumerate several autoclass blocks for a module. This only addresses the second bullet in the problem description and not the first. It is also tedious for modules containing many class definitions.



```

## BM25 repository view (C5_bm25_methods)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sphinx/ext/autodoc/__init__.py  ◀ GOLD
  L820 Documenter.document_members(self, all_members: bool=False) -> None  ◀ GOLD
  L890 Documenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None  ◀ GOLD
  L667 Documenter.filter_members(self, members: ObjectMembers, want_all: bool) -> List[Tuple[str, Any, bool]]  ◀ GOLD
  L639 Documenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]  ◀ GOLD
  L1808 ClassDocumenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None  ◀ GOLD
  L1717 ClassDocumenter.get_doc(self, ignore: int=None) -> Optional[List[List[str]]]  ◀ GOLD
  L372 Documenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]  ◀ GOLD
  L1083 ModuleDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]  ◀ GOLD
  L187 cut_lines(pre: int, post: int=0, what: str=None) -> Callable  ◀ GOLD
  L112 inherited_members_option(arg: Any) -> Union[object, Set[str]]  ◀ GOLD
  L1698 ClassDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]  ◀ GOLD
  L596 Documenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None  ◀ GOLD
  L1155 ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]  ◀ GOLD
  L471 Documenter.format_name(self) -> str  ◀ GOLD
  L171 merge_members_option(options: Dict) -> None  ◀ GOLD
  L96 members_set_option(arg: Any) -> Union[object, Set[str]]  ◀ GOLD
  L130 class_doc_from_option(arg: Any) -> Optional[str]  ◀ GOLD
  L1486 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]  ◀ GOLD
  L1134 ModuleLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]  ◀ GOLD
  L383 Documenter.parse_name(self) -> bool  ◀ GOLD
  L86 members_option(arg: Any) -> Union[object, List[str]]  ◀ GOLD
  L865 Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str) -> List[Tuple['Documenter', bool]]  ◀ GOLD
[#2] sphinx/ext/inheritance_diagram.py
  L156 InheritanceGraph._class_info(self, classes: List[Any], show_builtins: bool, private_bases: bool, parts: int, aliases: Dict[str, str], top_classes: List[Any]) -> List[Tuple[str, str, List[str], str]]
  L335 InheritanceDiagram.run(self) -> List[Node]
  L133 InheritanceGraph.__init__(self, class_names: List[str], currmodule: str, show_builtins: bool=False, private_bases: bool=False, parts: int=0, aliases: Dict[str, str]=None, top_classes: List[Any]=[]) -> None
  L92 import_classes(name: str, currmodule: str) -> Any
  L149 InheritanceGraph._import_classes(self, class_names: List[str], currmodule: str) -> List[Any]
  L265 InheritanceGraph.generate_dot(self, name: str, urls: Dict={}, env: BuildEnvironment=None, graph_attrs: Dict={}, node_attrs: Dict={}, edge_attrs: Dict={}) -> str
[#3] sphinx/domains/python.py
  L622 PyObject.after_content(self) -> None
  L589 PyObject.before_content(self) -> None
  L102 type_to_xref(target: str, env: BuildEnvironment=None, suppress_prefix: bool=False) -> addnodes.pending_xref
[#4] doc/usage/extensions/example_google.py
  L74 module_level_function(param1, param2=None, *args, **kwargs)
  L128 example_generator(n)
  L257 ExampleClass.__special__(self)
  L276 ExampleClass._private(self)
  L193 ExampleClass.__init__(self, param1, param2, param3)
[#5] doc/usage/extensions/example_numpy.py
  L97 module_level_function(param1, param2=None, *args, **kwargs)
  L161 example_generator(n)
  L316 ExampleClass.__special__(self)
  L335 ExampleClass._private(self)
  L241 ExampleClass.__init__(self, param1, param2, param3)
[#6] sphinx/application.py
  L773 Sphinx.add_object_type(self, directivename: str, rolename: str, indextemplate: str='', parse_node: Callable=None, ref_nodeclass: Type[TextElement]=None, objname: str='', doc_field_types: List=[], override: bool=False) -> None
  L474 Sphinx.add_config_value(self, name: str, default: Any, rebuild: Union[bool, str], types: Any=()) -> None
  L542 Sphinx.add_node(self, node: Type[Element], override: bool=False, **kwargs: Tuple[Callable, Optional[Callable]]) -> None
  L1301 TemplateBridge.init(self, builder: 'Builder', theme: Theme=None, dirs: List[str]=None) -> None
  L1146 Sphinx.add_search_language(self, cls: Any) -> None
  L1108 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
  L424 Sphinx.emit(self, event: str, *args: Any, allowed_exceptions: Tuple[Type[Exception], ...]=()) -> List
  L586 Sphinx.add_enumerable_node(self, node: Type[Element], figtype: str, title_getter: TitleGetter=None, override: bool=False, **kwargs: Tuple[Callable, Callable]) -> None
  L991 Sphinx.add_css_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L523 Sphinx.set_translator(self, name: str, translator_class: Type[nodes.NodeVisitor], override: bool=False) -> None
  L615 Sphinx.add_directive(self, name: str, cls: Type[Directive], override: bool=False) -> None
  L840 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: Type[TextElement]=None, objname: str='', override: bool=False) -> None
  L1095 Sphinx.add_lexer(self, alias: str, lexer: Type[Lexer]) -> None
[#7] sphinx/ext/napoleon/__init__.py
  L395 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
  L345 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
[#8] sphinx/cmd/quickstart.py
  L183 ask_user(d: Dict) -> None
[#9] sphinx/ext/autosummary/__init__.py
  L196 get_documenter(app: Sphinx, obj: Any, parent: Any) -> Type[Documenter]
  L536 extract_summary(doc: List[str], document: Any) -> str
  L652 import_by_name(name: str, prefixes: List[str]=[None], grouped_exception: bool=True) -> Tuple[str, Any, Any, str]
  L326 Autosummary.get_items(self, names: List[str]) -> List[Tuple[str, str, str, str]]
[#10] sphinx/environment/adapters/toctree.py
  L41 TocTree.resolve(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False) -> Optional[Element]
[#11] sphinx/domains/__init__.py
  L97 Index.generate(self, docnames: Iterable[str]=None) -> Tuple[List[Tuple[str, List[IndexEntry]]], bool]
  L332 Domain.resolve_any_xref(self, env: 'BuildEnvironment', fromdocname: str, builder: 'Builder', target: str, node: pending_xref, contnode: Element) -> List[Tuple[str, Element]]
[#12] sphinx/domains/cpp.py
  L7667 CPPExprRole.run(self) -> Tuple[List[Node], List[system_message]]
  L5676 DefinitionParser._parse_expression_fallback(self, end: List[str], parser: Callable[[], ASTExpression], allow: bool=True) -> ASTExpression
[#13] sphinx/domains/c.py
  L3719 CExprRole.run(self) -> Tuple[List[Node], List[system_message]]
  L2494 DefinitionParser._parse_expression_fallback(self, end: List[str], parser: Callable[[], ASTExpression], allow: bool=True) -> ASTExpression
[#14] sphinx/ext/autosummary/generate.py
  L237 generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None) -> str
  L226 members_of(obj: Any, conf: Config) -> Sequence[str]
  L615 get_parser() -> argparse.ArgumentParser
  L190 ModuleScanner.scan(self, imported_members: bool) -> List[str]
[#15] sphinx/directives/__init__.py
  L134 ObjectDescription.run(self) -> List[Node]
[#16] sphinx/util/docstrings.py
  L52 prepare_docstring(s: str, ignore: int=None, tabsize: int=8) -> List[str]
[#17] sphinx/util/__init__.py
  L393 split_full_qualified_name(name: str) -> Tuple[Optional[str], str]
[#18] sphinx/environment/__init__.py
  L91 BuildEnvironment.__init__(self, app: 'Sphinx'=None)
  L481 BuildEnvironment.note_included(self, filename: str) -> None
  L327 BuildEnvironment.relfn2path(self, filename: str, docname: str=None) -> Tuple[str, str]
  L472 BuildEnvironment.note_dependency(self, filename: str) -> None
[#19] sphinx/domains/javascript.py
  L184 JSObject.after_content(self) -> None
  L148 JSObject.before_content(self) -> None
[#20] sphinx/util/inspect.py
  L801 getdoc(obj: Any, attrgetter: Callable=safe_getattr, allow_inherited: bool=False, cls: Any=None, name: str=None) -> str
  L377 safe_getattr(obj: Any, name: str, *defargs: Any) -> Any
[#21] sphinx/util/stemmer/porter.py
  L109 PorterStemmer.cvc(self, i: int) -> int
  L379 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
  L29 PorterStemmer.__init__(self) -> None
[#22] sphinx/ext/autodoc/importer.py
  L171 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]
  L142 get_module_members(module: Any) -> List[Tuple[str, Any]]
  L232 get_class_members(subject: Any, objpath: List[str], attrgetter: Callable) -> Dict[str, 'ObjectMember']
[#23] sphinx/builders/_epub_base.py
  L180 EpubBuilder.get_refnodes(self, doctree: Node, result: List[Dict[str, Any]]) -> List[Dict[str, Any]]
[#24] sphinx/ext/extlinks.py
  L87 make_link_role(name: str, base_url: str, caption: str) -> RoleFunction
[#25] sphinx/util/typing.py
  L108 restify(cls: Optional[Type], mode: str='fully-qualified-except-typing') -> str
[#26] sphinx/ext/doctest.py
  L369 DocTestBuilder.get_line_number(node: Node) -> int
[#27] sphinx/ext/coverage.py
  L136 CoverageBuilder.build_py_coverage(self) -> None
[#28] sphinx/search/__init__.py
  L82 SearchLanguage.stem(self, word: str) -> str
[#29] sphinx/environment/collectors/asset.py
  L34 ImageCollector.process_doc(self, app: Sphinx, doctree: nodes.document) -> None
[#30] sphinx/config.py
  L350 convert_source_suffix(app: 'Sphinx', config: Config) -> None
[#31] sphinx/transforms/post_transforms/__init__.py
  L115 ReferencesResolver.resolve_anyref(self, refdoc: str, node: pending_xref, contnode: Element) -> Element
[#32] sphinx/testing/path.py
  L75 path.rmtree(self, ignore_errors: bool=False, onerror: Callable=None) -> None
[#33] sphinx/transforms/post_transforms/images.py
  L254 ImageConverter.convert(self, _from: str, _to: str) -> bool
```

## Pure 10k model response

```text
REASONING: The issue involves modifying the Sphinx documentation generation process to support multiple base classes for the `:inherited-members:` option. This requires changes to the `Documenter` class in the `sphinx.ext.autodoc` module, which handles the documentation generation for classes and modules.

FILES:
sphinx/ext/autodoc/__init__.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

```text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
inherited-members should support more than one class
**Is your feature request related to a problem? Please describe.**
I have two situations:
- A class inherits from multiple other classes. I want to document members from some of the base classes but ignore some of the base classes
- A module contains several class definitions that inherit from different classes that should all be ignored (e.g., classes that inherit from list or set or tuple). I want to ignore members from list, set, and tuple while documenting all other inherited members in classes in the module.

**Describe the solution you'd like**
The :inherited-members: option to automodule should accept a list of classes. If any of these classes are encountered as base classes when instantiating autoclass documentation, they should be ignored.

**Describe alternatives you've considered**
The alternative is to not use automodule, but instead manually enumerate several autoclass blocks for a module. This only addresses the second bullet in the problem description and not the first. It is also tedious for modules containing many class definitions.



</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sphinx/ext/autodoc/__init__.py
  L820 Documenter.document_members(self, all_members: bool=False) -> None
  L890 Documenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
  L667 Documenter.filter_members(self, members: ObjectMembers, want_all: bool) -> List[Tuple[str, Any, bool]]
  L639 Documenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L1808 ClassDocumenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
  L1717 ClassDocumenter.get_doc(self, ignore: int=None) -> Optional[List[List[str]]]
  L372 Documenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
  L1083 ModuleDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L187 cut_lines(pre: int, post: int=0, what: str=None) -> Callable
  L112 inherited_members_option(arg: Any) -> Union[object, Set[str]]
  L1698 ClassDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L596 Documenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L1155 ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
  L471 Documenter.format_name(self) -> str
  L171 merge_members_option(options: Dict) -> None
  L96 members_set_option(arg: Any) -> Union[object, Set[str]]
  L130 class_doc_from_option(arg: Any) -> Optional[str]
  L1486 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]
  L1134 ModuleLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
  L383 Documenter.parse_name(self) -> bool
  L86 members_option(arg: Any) -> Union[object, List[str]]
  L865 Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str) -> List[Tuple['Documenter', bool]]
sphinx/ext/inheritance_diagram.py
  L156 InheritanceGraph._class_info(self, classes: List[Any], show_builtins: bool, private_bases: bool, parts: int, aliases: Dict[str, str], top_classes: List[Any]) -> List[Tuple[str, str, List[str], str]]
  L335 InheritanceDiagram.run(self) -> List[Node]
  L133 InheritanceGraph.__init__(self, class_names: List[str], currmodule: str, show_builtins: bool=False, private_bases: bool=False, parts: int=0, aliases: Dict[str, str]=None, top_classes: List[Any]=[]) -> None
  L92 import_classes(name: str, currmodule: str) -> Any
  L149 InheritanceGraph._import_classes(self, class_names: List[str], currmodule: str) -> List[Any]
  L265 InheritanceGraph.generate_dot(self, name: str, urls: Dict={}, env: BuildEnvironment=None, graph_attrs: Dict={}, node_attrs: Dict={}, edge_attrs: Dict={}) -> str
sphinx/domains/python.py
  L622 PyObject.after_content(self) -> None
  L589 PyObject.before_content(self) -> None
  L102 type_to_xref(target: str, env: BuildEnvironment=None, suppress_prefix: bool=False) -> addnodes.pending_xref
doc/usage/extensions/example_google.py
  L74 module_level_function(param1, param2=None, *args, **kwargs)
  L128 example_generator(n)
  L257 ExampleClass.__special__(self)
  L276 ExampleClass._private(self)
  L193 ExampleClass.__init__(self, param1, param2, param3)
doc/usage/extensions/example_numpy.py
  L97 module_level_function(param1, param2=None, *args, **kwargs)
  L161 example_generator(n)
  L316 ExampleClass.__special__(self)
  L335 ExampleClass._private(self)
  L241 ExampleClass.__init__(self, param1, param2, param3)
sphinx/application.py
  L773 Sphinx.add_object_type(self, directivename: str, rolename: str, indextemplate: str='', parse_node: Callable=None, ref_nodeclass: Type[TextElement]=None, objname: str='', doc_field_types: List=[], override: bool=False) -> None
  L474 Sphinx.add_config_value(self, name: str, default: Any, rebuild: Union[bool, str], types: Any=()) -> None
  L542 Sphinx.add_node(self, node: Type[Element], override: bool=False, **kwargs: Tuple[Callable, Optional[Callable]]) -> None
  L1301 TemplateBridge.init(self, builder: 'Builder', theme: Theme=None, dirs: List[str]=None) -> None
  L1146 Sphinx.add_search_language(self, cls: Any) -> None
  L1108 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
  L424 Sphinx.emit(self, event: str, *args: Any, allowed_exceptions: Tuple[Type[Exception], ...]=()) -> List
  L586 Sphinx.add_enumerable_node(self, node: Type[Element], figtype: str, title_getter: TitleGetter=None, override: bool=False, **kwargs: Tuple[Callable, Callable]) -> None
  L991 Sphinx.add_css_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L523 Sphinx.set_translator(self, name: str, translator_class: Type[nodes.NodeVisitor], override: bool=False) -> None
  L615 Sphinx.add_directive(self, name: str, cls: Type[Directive], override: bool=False) -> None
  L840 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: Type[TextElement]=None, objname: str='', override: bool=False) -> None
  L1095 Sphinx.add_lexer(self, alias: str, lexer: Type[Lexer]) -> None
sphinx/ext/napoleon/__init__.py
  L395 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
  L345 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
sphinx/cmd/quickstart.py
  L183 ask_user(d: Dict) -> None
sphinx/ext/autosummary/__init__.py
  L196 get_documenter(app: Sphinx, obj: Any, parent: Any) -> Type[Documenter]
  L536 extract_summary(doc: List[str], document: Any) -> str
  L652 import_by_name(name: str, prefixes: List[str]=[None], grouped_exception: bool=True) -> Tuple[str, Any, Any, str]
  L326 Autosummary.get_items(self, names: List[str]) -> List[Tuple[str, str, str, str]]
sphinx/environment/adapters/toctree.py
  L41 TocTree.resolve(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False) -> Optional[Element]
sphinx/domains/__init__.py
  L97 Index.generate(self, docnames: Iterable[str]=None) -> Tuple[List[Tuple[str, List[IndexEntry]]], bool]
  L332 Domain.resolve_any_xref(self, env: 'BuildEnvironment', fromdocname: str, builder: 'Builder', target: str, node: pending_xref, contnode: Element) -> List[Tuple[str, Element]]
sphinx/domains/cpp.py
  L7667 CPPExprRole.run(self) -> Tuple[List[Node], List[system_message]]
  L5676 DefinitionParser._parse_expression_fallback(self, end: List[str], parser: Callable[[], ASTExpression], allow: bool=True) -> ASTExpression
sphinx/domains/c.py
  L3719 CExprRole.run(self) -> Tuple[List[Node], List[system_message]]
  L2494 DefinitionParser._parse_expression_fallback(self, end: List[str], parser: Callable[[], ASTExpression], allow: bool=True) -> ASTExpression
sphinx/ext/autosummary/generate.py
  L237 generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None) -> str
  L226 members_of(obj: Any, conf: Config) -> Sequence[str]
  L615 get_parser() -> argparse.ArgumentParser
  L190 ModuleScanner.scan(self, imported_members: bool) -> List[str]
sphinx/directives/__init__.py
  L134 ObjectDescription.run(self) -> List[Node]
sphinx/util/docstrings.py
  L52 prepare_docstring(s: str, ignore: int=None, tabsize: int=8) -> List[str]
sphinx/util/__init__.py
  L393 split_full_qualified_name(name: str) -> Tuple[Optional[str], str]
sphinx/environment/__init__.py
  L91 BuildEnvironment.__init__(self, app: 'Sphinx'=None)
  L481 BuildEnvironment.note_included(self, filename: str) -> None
  L327 BuildEnvironment.relfn2path(self, filename: str, docname: str=None) -> Tuple[str, str]
  L472 BuildEnvironment.note_dependency(self, filename: str) -> None
sphinx/domains/javascript.py
  L184 JSObject.after_content(self) -> None
  L148 JSObject.before_content(self) -> None
sphinx/util/inspect.py
  L801 getdoc(obj: Any, attrgetter: Callable=safe_getattr, allow_inherited: bool=False, cls: Any=None, name: str=None) -> str
  L377 safe_getattr(obj: Any, name: str, *defargs: Any) -> Any
sphinx/util/stemmer/porter.py
  L109 PorterStemmer.cvc(self, i: int) -> int
  L379 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
  L29 PorterStemmer.__init__(self) -> None
sphinx/ext/autodoc/importer.py
  L171 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]
  L142 get_module_members(module: Any) -> List[Tuple[str, Any]]
  L232 get_class_members(subject: Any, objpath: List[str], attrgetter: Callable) -> Dict[str, 'ObjectMember']
sphinx/builders/_epub_base.py
  L180 EpubBuilder.get_refnodes(self, doctree: Node, result: List[Dict[str, Any]]) -> List[Dict[str, Any]]
sphinx/ext/extlinks.py
  L87 make_link_role(name: str, base_url: str, caption: str) -> RoleFunction
sphinx/util/typing.py
  L108 restify(cls: Optional[Type], mode: str='fully-qualified-except-typing') -> str
sphinx/ext/doctest.py
  L369 DocTestBuilder.get_line_number(node: Node) -> int
sphinx/ext/coverage.py
  L136 CoverageBuilder.build_py_coverage(self) -> None
sphinx/search/__init__.py
  L82 SearchLanguage.stem(self, word: str) -> str
sphinx/environment/collectors/asset.py
  L34 ImageCollector.process_doc(self, app: Sphinx, doctree: nodes.document) -> None
sphinx/config.py
  L350 convert_source_suffix(app: 'Sphinx', config: Config) -> None
sphinx/transforms/post_transforms/__init__.py
  L115 ReferencesResolver.resolve_anyref(self, refdoc: str, node: pending_xref, contnode: Element) -> Element
sphinx/testing/path.py
  L75 path.rmtree(self, ignore_errors: bool=False, onerror: Callable=None) -> None
sphinx/transforms/post_transforms/images.py
  L254 ImageConverter.convert(self, _from: str, _to: str) -> bool
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
