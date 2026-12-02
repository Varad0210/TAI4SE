# sphinx-doc__sphinx-10325 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sphinx/ext/autodoc/__init__.py` |
| Gold in BM25 view | ✅ #1 of 37 files |
| View tokens | 4310 |
| SWE-agent hit@1 (`path_compatible`) | 2/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `sphinx/ext/autodoc/__init__.py` |
| SWE-agent `none` | ❌ | context_overflow | 25 | — |
| SWE-agent `mask` | ✅ | submitted | 6 | `sphinx/ext/autodoc/__init__.py` |
| SWE-agent `custom` | ✅ | submitted | 7 | `sphinx/ext/autodoc/__init__.py` |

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

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sphinx/ext/autodoc/__init__.py  ◀ GOLD
  L820 Documenter.document_members(self, all_members: bool=False) -> None  ◀ GOLD
    calls: Documenter.generate, Documenter.filter_members  ◀ GOLD
    called by: Documenter.generate  ◀ GOLD
  L890 Documenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None  ◀ GOLD
    calls: Documenter.document_members  ◀ GOLD
    called by: Documenter.document_members, ClassDocumenter.generate  ◀ GOLD
  L667 Documenter.filter_members(self, members: ObjectMembers, want_all: bool) -> List[Tuple[str, Any, bool]]  ◀ GOLD
    calls: getdoc, _All.append  ◀ GOLD
    called by: Documenter.document_members  ◀ GOLD
  L639 Documenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]  ◀ GOLD
    calls: get_object_members, _All.append  ◀ GOLD
    called by: Documenter.document_members  ◀ GOLD
  L1808 ClassDocumenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None  ◀ GOLD
    calls: Documenter.generate, Index.generate  ◀ GOLD
    called by: Documenter.document_members  ◀ GOLD
  L1717 ClassDocumenter.get_doc(self, ignore: int=None) -> Optional[List[List[str]]]  ◀ GOLD
    calls: prepare_docstring, getdoc, _All.append  ◀ GOLD
  L372 Documenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]  ◀ GOLD
    called by: Documenter.parse_name  ◀ GOLD
  L1083 ModuleDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]  ◀ GOLD
    calls: safe_getattr, _All.append  ◀ GOLD
    overrides: Documenter.get_object_members  ◀ GOLD
  L187 cut_lines(pre: int, post: int=0, what: str=None) -> Callable  ◀ GOLD
    calls: _All.append  ◀ GOLD
  L112 inherited_members_option(arg: Any) -> Union[object, Set[str]]  ◀ GOLD
  L1698 ClassDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]  ◀ GOLD
    calls: get_class_members, _All.append, warning [sphinx/jinja2glue.py]  ◀ GOLD
  L596 Documenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None  ◀ GOLD
    calls: _All.append  ◀ GOLD
    called by: Documenter.generate, Autosummary.get_items  ◀ GOLD
  L1155 ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]  ◀ GOLD
    overrides: Documenter.resolve_name  ◀ GOLD
  L471 Documenter.format_name(self) -> str  ◀ GOLD
    calls: SerialTasks.join, ParallelTasks.join  ◀ GOLD
  L171 merge_members_option(options: Dict) -> None  ◀ GOLD
    calls: _All.append  ◀ GOLD
  L96 members_set_option(arg: Any) -> Union[object, Set[str]]  ◀ GOLD
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split  ◀ GOLD
  L130 class_doc_from_option(arg: Any) -> Optional[str]  ◀ GOLD
  L1486 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]  ◀ GOLD
    calls: Sphinx.emit  ◀ GOLD
  L1134 ModuleLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]  ◀ GOLD
    overrides: Documenter.resolve_name  ◀ GOLD
  L383 Documenter.parse_name(self) -> bool  ◀ GOLD
    calls: Documenter.resolve_name  ◀ GOLD
    called by: Documenter.generate, Autosummary.get_items  ◀ GOLD
  L86 members_option(arg: Any) -> Union[object, List[str]]  ◀ GOLD
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split  ◀ GOLD
  L865 Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str) -> List[Tuple['Documenter', bool]]  ◀ GOLD
    calls: SearchLanguage.split, BaseSplitter.split  ◀ GOLD
    called by: Documenter.document_members  ◀ GOLD
  [bridge] L68 _All.append(self, item: Any) -> None  ◀ GOLD
    called by: Documenter.document_members, InheritanceGraph._class_info, Documenter.filter_members  ◀ GOLD
[#2] sphinx/ext/inheritance_diagram.py
  L156 InheritanceGraph._class_info(self, classes: List[Any], show_builtins: bool, private_bases: bool, parts: int, aliases: Dict[str, str], top_classes: List[Any]) -> List[Tuple[str, str, List[str], str]]
    calls: _All.append, SearchLanguage.split
    called by: InheritanceGraph.__init__
  L335 InheritanceDiagram.run(self) -> List[Node]
    calls: _All.append, SerialTasks.join, ParallelTasks.join
  L133 InheritanceGraph.__init__(self, class_names: List[str], currmodule: str, show_builtins: bool=False, private_bases: bool=False, parts: int=0, aliases: Dict[str, str]=None, top_classes: List[Any]=[]) -> None
    calls: InheritanceGraph._class_info, InheritanceGraph._import_classes
  L92 import_classes(name: str, currmodule: str) -> Any
    calls: _All.append
    called by: InheritanceGraph._import_classes
  L149 InheritanceGraph._import_classes(self, class_names: List[str], currmodule: str) -> List[Any]
    calls: import_classes
    called by: InheritanceGraph.__init__
  L265 InheritanceGraph.generate_dot(self, name: str, urls: Dict={}, env: BuildEnvironment=None, graph_attrs: Dict={}, node_attrs: Dict={}, edge_attrs: Dict={}) -> str
    calls: _All.append, SerialTasks.join, ParallelTasks.join
[#3] sphinx/domains/python.py
  L622 PyObject.after_content(self) -> None
  L589 PyObject.before_content(self) -> None
    calls: _All.append
  L102 type_to_xref(target: str, env: BuildEnvironment=None, suppress_prefix: bool=False) -> addnodes.pending_xref
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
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
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
    called by: Sphinx.add_enumerable_node
  L1301 TemplateBridge.init(self, builder: 'Builder', theme: Theme=None, dirs: List[str]=None) -> None
  L1146 Sphinx.add_search_language(self, cls: Any) -> None
  L1108 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
    calls: Sphinx.add_directive
  L424 Sphinx.emit(self, event: str, *args: Any, allowed_exceptions: Tuple[Type[Exception], ...]=()) -> List
    called by: ObjectDescription.run, ClassDocumenter._get_signature
  L586 Sphinx.add_enumerable_node(self, node: Type[Element], figtype: str, title_getter: TitleGetter=None, override: bool=False, **kwargs: Tuple[Callable, Callable]) -> None
    calls: Sphinx.add_node
  L991 Sphinx.add_css_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L523 Sphinx.set_translator(self, name: str, translator_class: Type[nodes.NodeVisitor], override: bool=False) -> None
  L615 Sphinx.add_directive(self, name: str, cls: Type[Directive], override: bool=False) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
    called by: Sphinx.add_autodocumenter
  L840 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: Type[TextElement]=None, objname: str='', override: bool=False) -> None
  L1095 Sphinx.add_lexer(self, alias: str, lexer: Type[Lexer]) -> None
[#7] sphinx/ext/napoleon/__init__.py
  L395 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L345 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
[#8] sphinx/cmd/quickstart.py
  L183 ask_user(d: Dict) -> None
    calls: _All.append, SerialTasks.join, ParallelTasks.join
[#9] sphinx/ext/autosummary/__init__.py
  L196 get_documenter(app: Sphinx, obj: Any, parent: Any) -> Type[Documenter]
    called by: generate_autosummary_content
  L536 extract_summary(doc: List[str], document: Any) -> str
    calls: SerialTasks.join, ParallelTasks.join
    called by: Autosummary.get_items
  L652 import_by_name(name: str, prefixes: List[str]=[None], grouped_exception: bool=True) -> Tuple[str, Any, Any, str]
    calls: _All.append, SerialTasks.join, ParallelTasks.join
  L326 Autosummary.get_items(self, names: List[str]) -> List[Tuple[str, str, str, str]]
    calls: extract_summary, Documenter.add_content, Documenter.parse_name
[#10] sphinx/environment/adapters/toctree.py
  L41 TocTree.resolve(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False) -> Optional[Element]
    calls: _All.append, SerialTasks.join, ParallelTasks.join
[#11] sphinx/domains/__init__.py
  L97 Index.generate(self, docnames: Iterable[str]=None) -> Tuple[List[Tuple[str, List[IndexEntry]]], bool]
    called by: Documenter.document_members, ClassDocumenter.generate
  L332 Domain.resolve_any_xref(self, env: 'BuildEnvironment', fromdocname: str, builder: 'Builder', target: str, node: pending_xref, contnode: Element) -> List[Tuple[str, Element]]
    called by: ReferencesResolver.resolve_anyref
[#12] sphinx/domains/cpp.py
  L7667 CPPExprRole.run(self) -> Tuple[List[Node], List[system_message]]
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L5676 DefinitionParser._parse_expression_fallback(self, end: List[str], parser: Callable[[], ASTExpression], allow: bool=True) -> ASTExpression
    calls: _All.append
[#13] sphinx/domains/c.py
  L3719 CExprRole.run(self) -> Tuple[List[Node], List[system_message]]
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L2494 DefinitionParser._parse_expression_fallback(self, end: List[str], parser: Callable[[], ASTExpression], allow: bool=True) -> ASTExpression
    calls: _All.append
[#14] sphinx/ext/autosummary/generate.py
  L237 generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None) -> str
    calls: get_documenter, split_full_qualified_name, members_of
  L226 members_of(obj: Any, conf: Config) -> Sequence[str]
    called by: generate_autosummary_content, ModuleScanner.scan
  L615 get_parser() -> argparse.ArgumentParser
  L190 ModuleScanner.scan(self, imported_members: bool) -> List[str]
    calls: members_of, safe_getattr
    called by: generate_autosummary_content
[#15] sphinx/directives/__init__.py
  L134 ObjectDescription.run(self) -> List[Node]
    calls: Sphinx.emit, _All.append, SearchLanguage.split
[#16] sphinx/util/docstrings.py
  L52 prepare_docstring(s: str, ignore: int=None, tabsize: int=8) -> List[str]
    calls: _All.append
    called by: ClassDocumenter.get_doc
[#17] sphinx/util/__init__.py
  L393 split_full_qualified_name(name: str) -> Tuple[Optional[str], str]
    calls: SerialTasks.join, ParallelTasks.join
    called by: generate_autosummary_content
[#18] sphinx/environment/__init__.py
  L91 BuildEnvironment.__init__(self, app: 'Sphinx'=None)
  L481 BuildEnvironment.note_included(self, filename: str) -> None
  L327 BuildEnvironment.relfn2path(self, filename: str, docname: str=None) -> Tuple[str, str]
    calls: SerialTasks.join, ParallelTasks.join
    called by: ImageCollector.process_doc
  L472 BuildEnvironment.note_dependency(self, filename: str) -> None
[#19] sphinx/domains/javascript.py
  L184 JSObject.after_content(self) -> None
  L148 JSObject.before_content(self) -> None
    calls: _All.append
[#20] sphinx/util/inspect.py
  L801 getdoc(obj: Any, attrgetter: Callable=safe_getattr, allow_inherited: bool=False, cls: Any=None, name: str=None) -> str
    calls: safe_getattr
    called by: Documenter.filter_members, ClassDocumenter.get_doc
  L377 safe_getattr(obj: Any, name: str, *defargs: Any) -> Any
    called by: generate_autosummary_content, ModuleDocumenter.get_object_members, getdoc
[#21] sphinx/util/stemmer/porter.py
  L109 PorterStemmer.cvc(self, i: int) -> int
  L379 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
  L29 PorterStemmer.__init__(self) -> None
[#22] sphinx/ext/autodoc/importer.py
  L171 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]
    calls: safe_getattr, SerialTasks.join
    called by: Documenter.get_object_members
  L142 get_module_members(module: Any) -> List[Tuple[str, Any]]
    calls: safe_getattr
    called by: generate_autosummary_content
  L232 get_class_members(subject: Any, objpath: List[str], attrgetter: Callable) -> Dict[str, 'ObjectMember']
    calls: safe_getattr
    called by: generate_autosummary_content, ClassDocumenter.get_object_members
[#23] sphinx/builders/_epub_base.py
  L180 EpubBuilder.get_refnodes(self, doctree: Node, result: List[Dict[str, Any]]) -> List[Dict[str, Any]]
    calls: _All.append
[#24] sphinx/ext/extlinks.py
  L87 make_link_role(name: str, base_url: str, caption: str) -> RoleFunction
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
[#25] sphinx/util/typing.py
  L108 restify(cls: Optional[Type], mode: str='fully-qualified-except-typing') -> str
    calls: SerialTasks.join, ParallelTasks.join
[#26] sphinx/ext/doctest.py
  L369 DocTestBuilder.get_line_number(node: Node) -> int
[#27] sphinx/ext/coverage.py
  L136 CoverageBuilder.build_py_coverage(self) -> None
    calls: safe_getattr, _All.append, warning [sphinx/jinja2glue.py]
[#28] sphinx/search/__init__.py
  L82 SearchLanguage.stem(self, word: str) -> str
  [bridge] L74 SearchLanguage.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
[#29] sphinx/environment/collectors/asset.py
  L34 ImageCollector.process_doc(self, app: Sphinx, doctree: nodes.document) -> None
    calls: BuildEnvironment.relfn2path, SerialTasks.join, ParallelTasks.join
[#30] sphinx/config.py
  L350 convert_source_suffix(app: 'Sphinx', config: Config) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
[#31] sphinx/transforms/post_transforms/__init__.py
  L115 ReferencesResolver.resolve_anyref(self, refdoc: str, node: pending_xref, contnode: Element) -> Element
    calls: Domain.resolve_any_xref, _All.append, SerialTasks.join
[#32] sphinx/testing/path.py
  L75 path.rmtree(self, ignore_errors: bool=False, onerror: Callable=None) -> None
[#33] sphinx/transforms/post_transforms/images.py
  L254 ImageConverter.convert(self, _from: str, _to: str) -> bool
[#34] sphinx/util/parallel.py
  [bridge] L38 SerialTasks.join(self) -> None
    called by: Documenter.document_members, Documenter.filter_members, InheritanceDiagram.run
  [bridge] L90 ParallelTasks.join(self) -> None
    called by: Documenter.document_members, Documenter.filter_members, InheritanceDiagram.run
[#35] sphinx/jinja2glue.py
  [bridge] L102 warning(context: Dict, message: str, *args: Any, **kwargs: Any) -> str
    called by: Documenter.generate, Documenter.filter_members, InheritanceDiagram.run
[#36] sphinx/testing/fixtures.py
  [bridge] L162 warning(app: SphinxTestApp) -> StringIO
    called by: Documenter.generate, Documenter.filter_members, InheritanceDiagram.run
[#37] sphinx/search/ja.py
  [bridge] L37 BaseSplitter.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
  [bridge] L57 MecabSplitter.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
  [bridge] L127 JanomeSplitter.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
  [bridge] L416 DefaultSplitter.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
```

## Pure 10k model response

```text
REASONING: The issue involves modifying the `automodule` directive in Sphinx to support inheriting from multiple classes and ignoring specific base classes. This requires changes to the `Documenter` class within the `sphinx.ext.autodoc` module, which handles the generation of documentation for classes.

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
    calls: Documenter.generate, Documenter.filter_members
    called by: Documenter.generate
  L890 Documenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
    calls: Documenter.document_members
    called by: Documenter.document_members, ClassDocumenter.generate
  L667 Documenter.filter_members(self, members: ObjectMembers, want_all: bool) -> List[Tuple[str, Any, bool]]
    calls: getdoc, _All.append
    called by: Documenter.document_members
  L639 Documenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: get_object_members, _All.append
    called by: Documenter.document_members
  L1808 ClassDocumenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
    calls: Documenter.generate, Index.generate
    called by: Documenter.document_members
  L1717 ClassDocumenter.get_doc(self, ignore: int=None) -> Optional[List[List[str]]]
    calls: prepare_docstring, getdoc, _All.append
  L372 Documenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
    called by: Documenter.parse_name
  L1083 ModuleDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: safe_getattr, _All.append
    overrides: Documenter.get_object_members
  L187 cut_lines(pre: int, post: int=0, what: str=None) -> Callable
    calls: _All.append
  L112 inherited_members_option(arg: Any) -> Union[object, Set[str]]
  L1698 ClassDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: get_class_members, _All.append, warning [sphinx/jinja2glue.py]
  L596 Documenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: _All.append
    called by: Documenter.generate, Autosummary.get_items
  L1155 ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
    overrides: Documenter.resolve_name
  L471 Documenter.format_name(self) -> str
    calls: SerialTasks.join, ParallelTasks.join
  L171 merge_members_option(options: Dict) -> None
    calls: _All.append
  L96 members_set_option(arg: Any) -> Union[object, Set[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L130 class_doc_from_option(arg: Any) -> Optional[str]
  L1486 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]
    calls: Sphinx.emit
  L1134 ModuleLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
    overrides: Documenter.resolve_name
  L383 Documenter.parse_name(self) -> bool
    calls: Documenter.resolve_name
    called by: Documenter.generate, Autosummary.get_items
  L86 members_option(arg: Any) -> Union[object, List[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L865 Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str) -> List[Tuple['Documenter', bool]]
    calls: SearchLanguage.split, BaseSplitter.split
    called by: Documenter.document_members
  [bridge] L68 _All.append(self, item: Any) -> None
    called by: Documenter.document_members, InheritanceGraph._class_info, Documenter.filter_members
sphinx/ext/inheritance_diagram.py
  L156 InheritanceGraph._class_info(self, classes: List[Any], show_builtins: bool, private_bases: bool, parts: int, aliases: Dict[str, str], top_classes: List[Any]) -> List[Tuple[str, str, List[str], str]]
    calls: _All.append, SearchLanguage.split
    called by: InheritanceGraph.__init__
  L335 InheritanceDiagram.run(self) -> List[Node]
    calls: _All.append, SerialTasks.join, ParallelTasks.join
  L133 InheritanceGraph.__init__(self, class_names: List[str], currmodule: str, show_builtins: bool=False, private_bases: bool=False, parts: int=0, aliases: Dict[str, str]=None, top_classes: List[Any]=[]) -> None
    calls: InheritanceGraph._class_info, InheritanceGraph._import_classes
  L92 import_classes(name: str, currmodule: str) -> Any
    calls: _All.append
    called by: InheritanceGraph._import_classes
  L149 InheritanceGraph._import_classes(self, class_names: List[str], currmodule: str) -> List[Any]
    calls: import_classes
    called by: InheritanceGraph.__init__
  L265 InheritanceGraph.generate_dot(self, name: str, urls: Dict={}, env: BuildEnvironment=None, graph_attrs: Dict={}, node_attrs: Dict={}, edge_attrs: Dict={}) -> str
    calls: _All.append, SerialTasks.join, ParallelTasks.join
sphinx/domains/python.py
  L622 PyObject.after_content(self) -> None
  L589 PyObject.before_content(self) -> None
    calls: _All.append
  L102 type_to_xref(target: str, env: BuildEnvironment=None, suppress_prefix: bool=False) -> addnodes.pending_xref
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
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
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
    called by: Sphinx.add_enumerable_node
  L1301 TemplateBridge.init(self, builder: 'Builder', theme: Theme=None, dirs: List[str]=None) -> None
  L1146 Sphinx.add_search_language(self, cls: Any) -> None
  L1108 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
    calls: Sphinx.add_directive
  L424 Sphinx.emit(self, event: str, *args: Any, allowed_exceptions: Tuple[Type[Exception], ...]=()) -> List
    called by: ObjectDescription.run, ClassDocumenter._get_signature
  L586 Sphinx.add_enumerable_node(self, node: Type[Element], figtype: str, title_getter: TitleGetter=None, override: bool=False, **kwargs: Tuple[Callable, Callable]) -> None
    calls: Sphinx.add_node
  L991 Sphinx.add_css_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L523 Sphinx.set_translator(self, name: str, translator_class: Type[nodes.NodeVisitor], override: bool=False) -> None
  L615 Sphinx.add_directive(self, name: str, cls: Type[Directive], override: bool=False) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
    called by: Sphinx.add_autodocumenter
  L840 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: Type[TextElement]=None, objname: str='', override: bool=False) -> None
  L1095 Sphinx.add_lexer(self, alias: str, lexer: Type[Lexer]) -> None
sphinx/ext/napoleon/__init__.py
  L395 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L345 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
sphinx/cmd/quickstart.py
  L183 ask_user(d: Dict) -> None
    calls: _All.append, SerialTasks.join, ParallelTasks.join
sphinx/ext/autosummary/__init__.py
  L196 get_documenter(app: Sphinx, obj: Any, parent: Any) -> Type[Documenter]
    called by: generate_autosummary_content
  L536 extract_summary(doc: List[str], document: Any) -> str
    calls: SerialTasks.join, ParallelTasks.join
    called by: Autosummary.get_items
  L652 import_by_name(name: str, prefixes: List[str]=[None], grouped_exception: bool=True) -> Tuple[str, Any, Any, str]
    calls: _All.append, SerialTasks.join, ParallelTasks.join
  L326 Autosummary.get_items(self, names: List[str]) -> List[Tuple[str, str, str, str]]
    calls: extract_summary, Documenter.add_content, Documenter.parse_name
sphinx/environment/adapters/toctree.py
  L41 TocTree.resolve(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False) -> Optional[Element]
    calls: _All.append, SerialTasks.join, ParallelTasks.join
sphinx/domains/__init__.py
  L97 Index.generate(self, docnames: Iterable[str]=None) -> Tuple[List[Tuple[str, List[IndexEntry]]], bool]
    called by: Documenter.document_members, ClassDocumenter.generate
  L332 Domain.resolve_any_xref(self, env: 'BuildEnvironment', fromdocname: str, builder: 'Builder', target: str, node: pending_xref, contnode: Element) -> List[Tuple[str, Element]]
    called by: ReferencesResolver.resolve_anyref
sphinx/domains/cpp.py
  L7667 CPPExprRole.run(self) -> Tuple[List[Node], List[system_message]]
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L5676 DefinitionParser._parse_expression_fallback(self, end: List[str], parser: Callable[[], ASTExpression], allow: bool=True) -> ASTExpression
    calls: _All.append
sphinx/domains/c.py
  L3719 CExprRole.run(self) -> Tuple[List[Node], List[system_message]]
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L2494 DefinitionParser._parse_expression_fallback(self, end: List[str], parser: Callable[[], ASTExpression], allow: bool=True) -> ASTExpression
    calls: _All.append
sphinx/ext/autosummary/generate.py
  L237 generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None) -> str
    calls: get_documenter, split_full_qualified_name, members_of
  L226 members_of(obj: Any, conf: Config) -> Sequence[str]
    called by: generate_autosummary_content, ModuleScanner.scan
  L615 get_parser() -> argparse.ArgumentParser
  L190 ModuleScanner.scan(self, imported_members: bool) -> List[str]
    calls: members_of, safe_getattr
    called by: generate_autosummary_content
sphinx/directives/__init__.py
  L134 ObjectDescription.run(self) -> List[Node]
    calls: Sphinx.emit, _All.append, SearchLanguage.split
sphinx/util/docstrings.py
  L52 prepare_docstring(s: str, ignore: int=None, tabsize: int=8) -> List[str]
    calls: _All.append
    called by: ClassDocumenter.get_doc
sphinx/util/__init__.py
  L393 split_full_qualified_name(name: str) -> Tuple[Optional[str], str]
    calls: SerialTasks.join, ParallelTasks.join
    called by: generate_autosummary_content
sphinx/environment/__init__.py
  L91 BuildEnvironment.__init__(self, app: 'Sphinx'=None)
  L481 BuildEnvironment.note_included(self, filename: str) -> None
  L327 BuildEnvironment.relfn2path(self, filename: str, docname: str=None) -> Tuple[str, str]
    calls: SerialTasks.join, ParallelTasks.join
    called by: ImageCollector.process_doc
  L472 BuildEnvironment.note_dependency(self, filename: str) -> None
sphinx/domains/javascript.py
  L184 JSObject.after_content(self) -> None
  L148 JSObject.before_content(self) -> None
    calls: _All.append
sphinx/util/inspect.py
  L801 getdoc(obj: Any, attrgetter: Callable=safe_getattr, allow_inherited: bool=False, cls: Any=None, name: str=None) -> str
    calls: safe_getattr
    called by: Documenter.filter_members, ClassDocumenter.get_doc
  L377 safe_getattr(obj: Any, name: str, *defargs: Any) -> Any
    called by: generate_autosummary_content, ModuleDocumenter.get_object_members, getdoc
sphinx/util/stemmer/porter.py
  L109 PorterStemmer.cvc(self, i: int) -> int
  L379 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
  L29 PorterStemmer.__init__(self) -> None
sphinx/ext/autodoc/importer.py
  L171 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]
    calls: safe_getattr, SerialTasks.join
    called by: Documenter.get_object_members
  L142 get_module_members(module: Any) -> List[Tuple[str, Any]]
    calls: safe_getattr
    called by: generate_autosummary_content
  L232 get_class_members(subject: Any, objpath: List[str], attrgetter: Callable) -> Dict[str, 'ObjectMember']
    calls: safe_getattr
    called by: generate_autosummary_content, ClassDocumenter.get_object_members
sphinx/builders/_epub_base.py
  L180 EpubBuilder.get_refnodes(self, doctree: Node, result: List[Dict[str, Any]]) -> List[Dict[str, Any]]
    calls: _All.append
sphinx/ext/extlinks.py
  L87 make_link_role(name: str, base_url: str, caption: str) -> RoleFunction
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
sphinx/util/typing.py
  L108 restify(cls: Optional[Type], mode: str='fully-qualified-except-typing') -> str
    calls: SerialTasks.join, ParallelTasks.join
sphinx/ext/doctest.py
  L369 DocTestBuilder.get_line_number(node: Node) -> int
sphinx/ext/coverage.py
  L136 CoverageBuilder.build_py_coverage(self) -> None
    calls: safe_getattr, _All.append, warning [sphinx/jinja2glue.py]
sphinx/search/__init__.py
  L82 SearchLanguage.stem(self, word: str) -> str
  [bridge] L74 SearchLanguage.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
sphinx/environment/collectors/asset.py
  L34 ImageCollector.process_doc(self, app: Sphinx, doctree: nodes.document) -> None
    calls: BuildEnvironment.relfn2path, SerialTasks.join, ParallelTasks.join
sphinx/config.py
  L350 convert_source_suffix(app: 'Sphinx', config: Config) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
sphinx/transforms/post_transforms/__init__.py
  L115 ReferencesResolver.resolve_anyref(self, refdoc: str, node: pending_xref, contnode: Element) -> Element
    calls: Domain.resolve_any_xref, _All.append, SerialTasks.join
sphinx/testing/path.py
  L75 path.rmtree(self, ignore_errors: bool=False, onerror: Callable=None) -> None
sphinx/transforms/post_transforms/images.py
  L254 ImageConverter.convert(self, _from: str, _to: str) -> bool
sphinx/util/parallel.py
  [bridge] L38 SerialTasks.join(self) -> None
    called by: Documenter.document_members, Documenter.filter_members, InheritanceDiagram.run
  [bridge] L90 ParallelTasks.join(self) -> None
    called by: Documenter.document_members, Documenter.filter_members, InheritanceDiagram.run
sphinx/jinja2glue.py
  [bridge] L102 warning(context: Dict, message: str, *args: Any, **kwargs: Any) -> str
    called by: Documenter.generate, Documenter.filter_members, InheritanceDiagram.run
sphinx/testing/fixtures.py
  [bridge] L162 warning(app: SphinxTestApp) -> StringIO
    called by: Documenter.generate, Documenter.filter_members, InheritanceDiagram.run
sphinx/search/ja.py
  [bridge] L37 BaseSplitter.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
  [bridge] L57 MecabSplitter.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
  [bridge] L127 JanomeSplitter.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
  [bridge] L416 DefaultSplitter.split(self, input: str) -> List[str]
    called by: InheritanceGraph._class_info, InheritanceDiagram.run, _skip_member
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
```

</details>
