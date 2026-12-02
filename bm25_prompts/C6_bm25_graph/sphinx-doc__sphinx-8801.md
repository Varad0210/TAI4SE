# sphinx-doc__sphinx-8801 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sphinx/ext/autodoc/importer.py` |
| Gold in BM25 view | ✅ #4 of 36 files |
| View tokens | 4153 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `sphinx/ext/autodoc/__init__.py`, `sphinx/ext/autodoc/documenter.py`, `sphinx/ext/autodoc/importer.py` (+5) |
| SWE-agent `none` | ❌ | submitted | 6 | `sphinx/ext/autodoc/__init__.py` |
| SWE-agent `mask` | ❌ | submitted | 6 | `sphinx/ext/autodoc/__init__.py` |
| SWE-agent `custom` | ❌ | submitted | 7 | `sphinx/ext/autodoc/__init__.py` |

## Issue

````text
autodoc: The annotation only member in superclass is treated as "undocumented"
**Describe the bug**
autodoc: The annotation only member in superclass is treated as "undocumented".

**To Reproduce**

```
# example.py
class Foo:
    """docstring"""
    attr1: int  #: docstring


class Bar(Foo):
    """docstring"""
    attr2: str  #: docstring
```
```
# index.rst
.. autoclass:: example.Bar
   :members:
   :inherited-members:
```

`Bar.attr1` is not documented. It will be shown if I give `:undoc-members:` option to the autoclass directive call. It seems the attribute is treated as undocumented.

**Expected behavior**
It should be shown.

**Your project**
No

**Screenshots**
No

**Environment info**
- OS: Mac
- Python version: 3.9.1
- Sphinx version: HEAD of 3.x
- Sphinx extensions: sphinx.ext.autodoc
- Extra tools: No

**Additional context**
No


````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] doc/usage/extensions/example_google.py
  L197 ExampleClass.__init__(self, param1, param2, param3)
  L261 ExampleClass.__special__(self)
  L45 function_with_types_in_docstring(param1, param2)
  L232 ExampleClass.readwrite_property(self)
  L132 example_generator(n)
  L280 ExampleClass._private(self)
  L78 module_level_function(param1, param2=None, *args, **kwargs)
[#2] doc/usage/extensions/example_numpy.py
  L245 ExampleClass.__init__(self, param1, param2, param3)
  L320 ExampleClass.__special__(self)
  L55 function_with_types_in_docstring(param1, param2)
  L285 ExampleClass.readwrite_property(self)
  L165 example_generator(n)
  L339 ExampleClass._private(self)
  L80 function_with_pep484_type_annotations(param1: int, param2: str) -> bool
  L101 module_level_function(param1, param2=None, *args, **kwargs)
[#3] sphinx/ext/autodoc/__init__.py
  L664 Documenter.filter_members(self, members: ObjectMembers, want_all: bool) -> List[Tuple[str, Any, bool]]
    calls: getdoc, warning [sphinx/jinja2glue.py]
    called by: Documenter.document_members
  L1044 ModuleDocumenter.get_module_members(self) -> Dict[str, ObjectMember]
    calls: SerialTasks.join, ParallelTasks.join
    called by: ModuleDocumenter.get_object_members
  L593 Documenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: Documenter.get_doc
    called by: ClassDocumenter.add_content, Documenter.generate
  L1652 ClassDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
    calls: prepare_docstring
    called by: AttributeDocumenter.get_doc, DocstringSignatureMixin.get_doc
  L543 Documenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
    calls: prepare_docstring
    called by: Documenter.add_content, AttributeDocumenter.get_doc
  L636 Documenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: get_object_members, warning [sphinx/jinja2glue.py]
    called by: Documenter.document_members
  L1704 ClassDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: Documenter.add_content, AttributeDocumenter.add_content
    called by: AttributeDocumenter.add_content
  L169 merge_members_option(options: Dict) -> None
  L1459 ClassDocumenter.import_object(self, raiseerror: bool=False) -> bool
  L814 Documenter.document_members(self, all_members: bool=False) -> None
    calls: Documenter.filter_members, Documenter.get_object_members, Documenter.generate
  L154 merge_special_members_option(options: Dict) -> None
    calls: DocumenterBridge.warn, Autosummary.warn, BaseParser.warn
  L884 Documenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
    calls: Documenter.add_content, Documenter.document_members
    called by: Documenter.document_members
  L1470 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]
  L102 members_set_option(arg: Any) -> Union[object, Set[str]]
    calls: DocumenterBridge.warn, Autosummary.warn, BaseParser.warn
  L1714 ClassDocumenter.document_members(self, all_members: bool=False) -> None
    calls: Documenter.document_members
  L185 cut_lines(pre: int, post: int=0, what: str=None) -> Callable
  L2531 AttributeDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: Documenter.add_content, ClassDocumenter.add_content
    called by: ClassDocumenter.add_content
  L118 inherited_members_option(arg: Any) -> Union[object, Set[str]]
  L1179 DocstringSignatureMixin._find_signature(self, encoding: str=None) -> Tuple[str, str]
    calls: prepare_docstring, DocstringSignatureMixin.get_doc
    called by: DocstringStripSignatureMixin.format_signature
  L213 between(marker: str, what: Sequence[str]=None, keepempty: bool=False, exclude: bool=False) -> Callable
  L92 members_option(arg: Any) -> Union[object, List[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L2407 AttributeDocumenter.isinstanceattribute(self) -> bool
    calls: DocumenterBridge.warn, Autosummary.warn, BaseParser.warn
  L1988 DataDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: Documenter.add_content, ClassDocumenter.add_content
    called by: ClassDocumenter.add_content
  L2335 UninitializedInstanceAttributeMixin.import_object(self, raiseerror: bool=False) -> bool
    calls: UninitializedInstanceAttributeMixin.is_uninitialized_instance_attribute, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L1633 ClassDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: get_class_members, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L1071 ModuleDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: ModuleDocumenter.get_module_members, warning [sphinx/jinja2glue.py]
    overrides: Documenter.get_object_members
  L126 member_order_option(arg: Any) -> Optional[str]
  L2515 AttributeDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
    calls: ClassDocumenter.get_doc, Documenter.get_doc, DocstringSignatureMixin.get_doc
  L1719 ClassDocumenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
    calls: Documenter.generate
    called by: Documenter.document_members
  L111 exclude_members_option(arg: Any) -> Union[object, Set[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L464 Documenter.format_name(self) -> str
    calls: SerialTasks.join, ParallelTasks.join
  L1273 DocstringStripSignatureMixin.format_signature(self, **kwargs: Any) -> str
    calls: DocstringSignatureMixin._find_signature, Documenter.format_signature
  L2285 RuntimeInstanceAttributeMixin.import_object(self, raiseerror: bool=False) -> bool
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L2327 UninitializedInstanceAttributeMixin.is_uninitialized_instance_attribute(self, parent: Any) -> bool
    called by: UninitializedInstanceAttributeMixin.import_object
  L564 Documenter.process_doc(self, docstrings: List[List[str]]) -> Iterator[str]
    called by: Documenter.add_content
  L1143 ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
  L859 Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str) -> List[Tuple['Documenter', bool]]
    calls: SearchLanguage.split, BaseSplitter.split
    called by: Documenter.document_members
  L486 Documenter.format_signature(self, **kwargs: Any) -> str
    calls: warning [sphinx/jinja2glue.py]
    called by: Documenter.generate, DocstringStripSignatureMixin.format_signature
  L1245 DocstringSignatureMixin.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
    calls: ClassDocumenter.get_doc, Documenter.get_doc
    called by: DocstringSignatureMixin._find_signature
  L2625 setup(app: Sphinx) -> Dict[str, Any]
    calls: Sphinx.add_autodocumenter, Sphinx.add_config_value
[#4] sphinx/ext/autodoc/importer.py  ◀ GOLD
  L245 get_class_members(subject: Any, objpath: List[str], attrgetter: Callable) -> Dict[str, 'ObjectMember']  ◀ GOLD
    calls: SerialTasks.join, ParallelTasks.join  ◀ GOLD
    called by: ClassDocumenter.get_object_members  ◀ GOLD
  L184 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]  ◀ GOLD
    calls: SerialTasks.join, ParallelTasks.join  ◀ GOLD
    called by: Documenter.get_object_members  ◀ GOLD
  L144 get_module_members(module: Any) -> List[Tuple[str, Any]]  ◀ GOLD
    calls: DocumenterBridge.warn, Autosummary.warn, BaseParser.warn  ◀ GOLD
[#5] sphinx/ext/napoleon/__init__.py
  L353 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
  L403 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L297 setup(app: Sphinx) -> Dict[str, Any]
    calls: Sphinx.add_config_value
[#6] sphinx/application.py
  L797 Sphinx.add_object_type(self, directivename: str, rolename: str, indextemplate: str='', parse_node: Callable=None, ref_nodeclass: 'Type[TextElement]'=None, objname: str='', doc_field_types: List=[], override: bool=False) -> None
  L1082 Sphinx.add_latex_package(self, packagename: str, options: str=None, after_hyperref: bool=False) -> None
  L1124 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
    calls: Sphinx.add_directive
    called by: setup [sphinx/ext/autodoc/__init__.py]
  L956 Sphinx.add_js_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L864 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: 'Type[TextElement]'=None, objname: str='', override: bool=False) -> None
  L639 Sphinx.add_directive(self, name: str, cls: 'Type[Directive]', override: bool=False) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
    called by: Sphinx.add_autodocumenter
  L404 Sphinx.require_sphinx(self, version: str) -> None
  L497 Sphinx.add_config_value(self, name: str, default: Any, rebuild: Union[bool, str], types: Any=()) -> None
    called by: setup [sphinx/ext/napoleon/__init__.py], setup [sphinx/ext/autodoc/__init__.py]
  L610 Sphinx.add_enumerable_node(self, node: 'Type[Element]', figtype: str, title_getter: TitleGetter=None, override: bool=False, **kwargs: Tuple[Callable, Callable]) -> None
  L1007 Sphinx.add_css_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L1162 Sphinx.add_search_language(self, cls: Any) -> None
[#7] sphinx/ext/napoleon/docstring.py
  L858 GoogleDocstring._lookup_annotation(self, _name: str) -> str
  L828 GoogleDocstring._qualify_name(self, attr_name: str, klass: 'Type') -> str
[#8] sphinx/ext/autosummary/generate.py
  L229 generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None) -> str
    calls: get_documenter, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L596 get_parser() -> argparse.ArgumentParser
  L477 find_autosummary_in_docstring(name: str, module: str=None, filename: str=None) -> List[AutosummaryEntry]
    calls: getdoc, DocumenterBridge.warn, Autosummary.warn
[#9] utils/checks.py
  L34 sphinx_has_header(physical_line, filename, lines, line_number)
[#10] sphinx/ext/doctest.py
  L380 DocTestBuilder.get_line_number(node: Node) -> int
[#11] sphinx/util/typing.py
  L288 stringify(annotation: Any) -> str
[#12] sphinx/cmd/quickstart.py
  L210 ask_user(d: Dict) -> None
    calls: SerialTasks.join, ParallelTasks.join
[#13] sphinx/util/docstrings.py
  L47 prepare_docstring(s: str, ignore: int=None, tabsize: int=8) -> List[str]
    called by: ClassDocumenter.get_doc, Documenter.get_doc, DocstringSignatureMixin._find_signature
[#14] sphinx/ext/autodoc/mock.py
  L32 _MockObject.__new__(cls, *args: Any, **kwargs: Any) -> Any
[#15] sphinx/util/__init__.py
  L322 get_full_modname(modname: str, attribute: str) -> str
    calls: SearchLanguage.split, BaseSplitter.split
    called by: _get_full_modname
[#16] sphinx/environment/__init__.py
  L552 BuildEnvironment.resolve_toctree(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False) -> Node
[#17] sphinx/domains/python.py
  L384 PyObject.handle_signature(self, sig: str, signode: desc_signature) -> Tuple[str, str]
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
[#18] sphinx/ext/coverage.py
  L232 CoverageBuilder.write_py_coverage(self) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py], SerialTasks.join
  L141 CoverageBuilder.build_py_coverage(self) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
[#19] sphinx/registry.py
  L403 SphinxComponentRegistry.load_extension(self, app: 'Sphinx', extname: str) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
[#20] sphinx/util/stemmer/porter.py
  L383 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
[#21] sphinx/util/smartypants.py
  L239 educate_tokens(text_tokens: Iterable[Tuple[str, str]], attr: str=smartquotes.default_smartypants_attr, language: str='en') -> Generator[str, None, None]
[#22] sphinx/search/__init__.py
  L97 SearchLanguage.stem(self, word: str) -> str
  [bridge] L89 SearchLanguage.split(self, input: str) -> List[str]
    called by: _skip_member, generate_autosummary_content, members_set_option
[#23] sphinx/ext/autosummary/__init__.py
  L185 get_documenter(app: Sphinx, obj: Any, parent: Any) -> 'Type[Documenter]'
    called by: generate_autosummary_content
  [bridge] L438 Autosummary.warn(self, msg: str) -> None
    called by: Documenter.add_content, ClassDocumenter.get_doc, Documenter.get_doc
[#24] sphinx/extension.py
  L43 verify_needs_extensions(app: 'Sphinx', config: Config) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
[#25] sphinx/pycode/parser.py
  L47 get_lvar_names(node: ast.AST, self: ast.arg=None) -> List[str]
[#26] sphinx/util/inspect.py
  L892 getdoc(obj: Any, attrgetter: Callable=safe_getattr, allow_inherited: bool=False, cls: Any=None, name: str=None) -> str
    called by: Documenter.filter_members, ClassDocumenter.get_doc, Documenter.get_doc
[#27] sphinx/ext/viewcode.py
  L48 _get_full_modname(app: Sphinx, modname: str, attribute: str) -> Optional[str]
    calls: get_full_modname
[#28] sphinx/writers/texinfo.py
  L1466 TexinfoTranslator.visit_desc_annotation(self, node: Element) -> None
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
[#29] sphinx/config.py
  L318 eval_config_file(filename: str, tags: Tags) -> Dict[str, Any]
[#30] sphinx/directives/__init__.py
  L145 ObjectDescription.run(self) -> List[Node]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
[#31] sphinx/jinja2glue.py
  [bridge] L106 warning(context: Dict, message: str, *args: Any, **kwargs: Any) -> str
    called by: Documenter.filter_members, Documenter.get_object_members, Documenter.generate
[#32] sphinx/testing/fixtures.py
  [bridge] L172 warning(app: SphinxTestApp) -> StringIO
    called by: Documenter.filter_members, Documenter.get_object_members, Documenter.generate
[#33] sphinx/ext/autodoc/directive.py
  [bridge] L74 DocumenterBridge.warn(self, msg: str) -> None
    called by: Documenter.add_content, ClassDocumenter.get_doc, Documenter.get_doc
[#34] sphinx/util/cfamily.py
  [bridge] L293 BaseParser.warn(self, msg: str) -> None
    called by: Documenter.add_content, ClassDocumenter.get_doc, Documenter.get_doc
[#35] sphinx/util/parallel.py
  [bridge] L53 SerialTasks.join(self) -> None
    called by: Documenter.filter_members, get_class_members, ModuleDocumenter.get_module_members
  [bridge] L105 ParallelTasks.join(self) -> None
    called by: Documenter.filter_members, get_class_members, ModuleDocumenter.get_module_members
[#36] sphinx/search/ja.py
  [bridge] L45 BaseSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, generate_autosummary_content, members_set_option
  [bridge] L65 MecabSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, generate_autosummary_content, members_set_option
```

## Pure 10k model response

```text
REASONING: The issue is related to how autodoc handles annotations in superclass members. The `filter_members` method in `sphinx.ext.autodoc` is responsible for filtering out members based on their visibility. The problem arises when an annotation-only member in a superclass is not being recognized as documented.

FILES:
sphinx/ext/autodoc/__init__.py
sphinx/ext/autodoc/documenter.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/autodoc/inspect.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autodoc/importer.py
sphinx/ext/autodoc/visitor.py
sphinx/ext/autodoc/utils.py
sphinx/ext/autodoc/annotation.py
sphinx/ext/aut
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
autodoc: The annotation only member in superclass is treated as "undocumented"
**Describe the bug**
autodoc: The annotation only member in superclass is treated as "undocumented".

**To Reproduce**

```
# example.py
class Foo:
    """docstring"""
    attr1: int  #: docstring


class Bar(Foo):
    """docstring"""
    attr2: str  #: docstring
```
```
# index.rst
.. autoclass:: example.Bar
   :members:
   :inherited-members:
```

`Bar.attr1` is not documented. It will be shown if I give `:undoc-members:` option to the autoclass directive call. It seems the attribute is treated as undocumented.

**Expected behavior**
It should be shown.

**Your project**
No

**Screenshots**
No

**Environment info**
- OS: Mac
- Python version: 3.9.1
- Sphinx version: HEAD of 3.x
- Sphinx extensions: sphinx.ext.autodoc
- Extra tools: No

**Additional context**
No


</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
doc/usage/extensions/example_google.py
  L197 ExampleClass.__init__(self, param1, param2, param3)
  L261 ExampleClass.__special__(self)
  L45 function_with_types_in_docstring(param1, param2)
  L232 ExampleClass.readwrite_property(self)
  L132 example_generator(n)
  L280 ExampleClass._private(self)
  L78 module_level_function(param1, param2=None, *args, **kwargs)
doc/usage/extensions/example_numpy.py
  L245 ExampleClass.__init__(self, param1, param2, param3)
  L320 ExampleClass.__special__(self)
  L55 function_with_types_in_docstring(param1, param2)
  L285 ExampleClass.readwrite_property(self)
  L165 example_generator(n)
  L339 ExampleClass._private(self)
  L80 function_with_pep484_type_annotations(param1: int, param2: str) -> bool
  L101 module_level_function(param1, param2=None, *args, **kwargs)
sphinx/ext/autodoc/__init__.py
  L664 Documenter.filter_members(self, members: ObjectMembers, want_all: bool) -> List[Tuple[str, Any, bool]]
    calls: getdoc, warning [sphinx/jinja2glue.py]
    called by: Documenter.document_members
  L1044 ModuleDocumenter.get_module_members(self) -> Dict[str, ObjectMember]
    calls: SerialTasks.join, ParallelTasks.join
    called by: ModuleDocumenter.get_object_members
  L593 Documenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: Documenter.get_doc
    called by: ClassDocumenter.add_content, Documenter.generate
  L1652 ClassDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
    calls: prepare_docstring
    called by: AttributeDocumenter.get_doc, DocstringSignatureMixin.get_doc
  L543 Documenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
    calls: prepare_docstring
    called by: Documenter.add_content, AttributeDocumenter.get_doc
  L636 Documenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: get_object_members, warning [sphinx/jinja2glue.py]
    called by: Documenter.document_members
  L1704 ClassDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: Documenter.add_content, AttributeDocumenter.add_content
    called by: AttributeDocumenter.add_content
  L169 merge_members_option(options: Dict) -> None
  L1459 ClassDocumenter.import_object(self, raiseerror: bool=False) -> bool
  L814 Documenter.document_members(self, all_members: bool=False) -> None
    calls: Documenter.filter_members, Documenter.get_object_members, Documenter.generate
  L154 merge_special_members_option(options: Dict) -> None
    calls: DocumenterBridge.warn, Autosummary.warn, BaseParser.warn
  L884 Documenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
    calls: Documenter.add_content, Documenter.document_members
    called by: Documenter.document_members
  L1470 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]
  L102 members_set_option(arg: Any) -> Union[object, Set[str]]
    calls: DocumenterBridge.warn, Autosummary.warn, BaseParser.warn
  L1714 ClassDocumenter.document_members(self, all_members: bool=False) -> None
    calls: Documenter.document_members
  L185 cut_lines(pre: int, post: int=0, what: str=None) -> Callable
  L2531 AttributeDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: Documenter.add_content, ClassDocumenter.add_content
    called by: ClassDocumenter.add_content
  L118 inherited_members_option(arg: Any) -> Union[object, Set[str]]
  L1179 DocstringSignatureMixin._find_signature(self, encoding: str=None) -> Tuple[str, str]
    calls: prepare_docstring, DocstringSignatureMixin.get_doc
    called by: DocstringStripSignatureMixin.format_signature
  L213 between(marker: str, what: Sequence[str]=None, keepempty: bool=False, exclude: bool=False) -> Callable
  L92 members_option(arg: Any) -> Union[object, List[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L2407 AttributeDocumenter.isinstanceattribute(self) -> bool
    calls: DocumenterBridge.warn, Autosummary.warn, BaseParser.warn
  L1988 DataDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
    calls: Documenter.add_content, ClassDocumenter.add_content
    called by: ClassDocumenter.add_content
  L2335 UninitializedInstanceAttributeMixin.import_object(self, raiseerror: bool=False) -> bool
    calls: UninitializedInstanceAttributeMixin.is_uninitialized_instance_attribute, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L1633 ClassDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: get_class_members, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L1071 ModuleDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
    calls: ModuleDocumenter.get_module_members, warning [sphinx/jinja2glue.py]
    overrides: Documenter.get_object_members
  L126 member_order_option(arg: Any) -> Optional[str]
  L2515 AttributeDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
    calls: ClassDocumenter.get_doc, Documenter.get_doc, DocstringSignatureMixin.get_doc
  L1719 ClassDocumenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
    calls: Documenter.generate
    called by: Documenter.document_members
  L111 exclude_members_option(arg: Any) -> Union[object, Set[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L464 Documenter.format_name(self) -> str
    calls: SerialTasks.join, ParallelTasks.join
  L1273 DocstringStripSignatureMixin.format_signature(self, **kwargs: Any) -> str
    calls: DocstringSignatureMixin._find_signature, Documenter.format_signature
  L2285 RuntimeInstanceAttributeMixin.import_object(self, raiseerror: bool=False) -> bool
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L2327 UninitializedInstanceAttributeMixin.is_uninitialized_instance_attribute(self, parent: Any) -> bool
    called by: UninitializedInstanceAttributeMixin.import_object
  L564 Documenter.process_doc(self, docstrings: List[List[str]]) -> Iterator[str]
    called by: Documenter.add_content
  L1143 ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
  L859 Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str) -> List[Tuple['Documenter', bool]]
    calls: SearchLanguage.split, BaseSplitter.split
    called by: Documenter.document_members
  L486 Documenter.format_signature(self, **kwargs: Any) -> str
    calls: warning [sphinx/jinja2glue.py]
    called by: Documenter.generate, DocstringStripSignatureMixin.format_signature
  L1245 DocstringSignatureMixin.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
    calls: ClassDocumenter.get_doc, Documenter.get_doc
    called by: DocstringSignatureMixin._find_signature
  L2625 setup(app: Sphinx) -> Dict[str, Any]
    calls: Sphinx.add_autodocumenter, Sphinx.add_config_value
sphinx/ext/autodoc/importer.py
  L245 get_class_members(subject: Any, objpath: List[str], attrgetter: Callable) -> Dict[str, 'ObjectMember']
    calls: SerialTasks.join, ParallelTasks.join
    called by: ClassDocumenter.get_object_members
  L184 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]
    calls: SerialTasks.join, ParallelTasks.join
    called by: Documenter.get_object_members
  L144 get_module_members(module: Any) -> List[Tuple[str, Any]]
    calls: DocumenterBridge.warn, Autosummary.warn, BaseParser.warn
sphinx/ext/napoleon/__init__.py
  L353 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
  L403 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L297 setup(app: Sphinx) -> Dict[str, Any]
    calls: Sphinx.add_config_value
sphinx/application.py
  L797 Sphinx.add_object_type(self, directivename: str, rolename: str, indextemplate: str='', parse_node: Callable=None, ref_nodeclass: 'Type[TextElement]'=None, objname: str='', doc_field_types: List=[], override: bool=False) -> None
  L1082 Sphinx.add_latex_package(self, packagename: str, options: str=None, after_hyperref: bool=False) -> None
  L1124 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
    calls: Sphinx.add_directive
    called by: setup [sphinx/ext/autodoc/__init__.py]
  L956 Sphinx.add_js_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L864 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: 'Type[TextElement]'=None, objname: str='', override: bool=False) -> None
  L639 Sphinx.add_directive(self, name: str, cls: 'Type[Directive]', override: bool=False) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
    called by: Sphinx.add_autodocumenter
  L404 Sphinx.require_sphinx(self, version: str) -> None
  L497 Sphinx.add_config_value(self, name: str, default: Any, rebuild: Union[bool, str], types: Any=()) -> None
    called by: setup [sphinx/ext/napoleon/__init__.py], setup [sphinx/ext/autodoc/__init__.py]
  L610 Sphinx.add_enumerable_node(self, node: 'Type[Element]', figtype: str, title_getter: TitleGetter=None, override: bool=False, **kwargs: Tuple[Callable, Callable]) -> None
  L1007 Sphinx.add_css_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L1162 Sphinx.add_search_language(self, cls: Any) -> None
sphinx/ext/napoleon/docstring.py
  L858 GoogleDocstring._lookup_annotation(self, _name: str) -> str
  L828 GoogleDocstring._qualify_name(self, attr_name: str, klass: 'Type') -> str
sphinx/ext/autosummary/generate.py
  L229 generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None) -> str
    calls: get_documenter, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L596 get_parser() -> argparse.ArgumentParser
  L477 find_autosummary_in_docstring(name: str, module: str=None, filename: str=None) -> List[AutosummaryEntry]
    calls: getdoc, DocumenterBridge.warn, Autosummary.warn
utils/checks.py
  L34 sphinx_has_header(physical_line, filename, lines, line_number)
sphinx/ext/doctest.py
  L380 DocTestBuilder.get_line_number(node: Node) -> int
sphinx/util/typing.py
  L288 stringify(annotation: Any) -> str
sphinx/cmd/quickstart.py
  L210 ask_user(d: Dict) -> None
    calls: SerialTasks.join, ParallelTasks.join
sphinx/util/docstrings.py
  L47 prepare_docstring(s: str, ignore: int=None, tabsize: int=8) -> List[str]
    called by: ClassDocumenter.get_doc, Documenter.get_doc, DocstringSignatureMixin._find_signature
sphinx/ext/autodoc/mock.py
  L32 _MockObject.__new__(cls, *args: Any, **kwargs: Any) -> Any
sphinx/util/__init__.py
  L322 get_full_modname(modname: str, attribute: str) -> str
    calls: SearchLanguage.split, BaseSplitter.split
    called by: _get_full_modname
sphinx/environment/__init__.py
  L552 BuildEnvironment.resolve_toctree(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False) -> Node
sphinx/domains/python.py
  L384 PyObject.handle_signature(self, sig: str, signode: desc_signature) -> Tuple[str, str]
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
sphinx/ext/coverage.py
  L232 CoverageBuilder.write_py_coverage(self) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py], SerialTasks.join
  L141 CoverageBuilder.build_py_coverage(self) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
sphinx/registry.py
  L403 SphinxComponentRegistry.load_extension(self, app: 'Sphinx', extname: str) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
sphinx/util/stemmer/porter.py
  L383 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
sphinx/util/smartypants.py
  L239 educate_tokens(text_tokens: Iterable[Tuple[str, str]], attr: str=smartquotes.default_smartypants_attr, language: str='en') -> Generator[str, None, None]
sphinx/search/__init__.py
  L97 SearchLanguage.stem(self, word: str) -> str
  [bridge] L89 SearchLanguage.split(self, input: str) -> List[str]
    called by: _skip_member, generate_autosummary_content, members_set_option
sphinx/ext/autosummary/__init__.py
  L185 get_documenter(app: Sphinx, obj: Any, parent: Any) -> 'Type[Documenter]'
    called by: generate_autosummary_content
  [bridge] L438 Autosummary.warn(self, msg: str) -> None
    called by: Documenter.add_content, ClassDocumenter.get_doc, Documenter.get_doc
sphinx/extension.py
  L43 verify_needs_extensions(app: 'Sphinx', config: Config) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
sphinx/pycode/parser.py
  L47 get_lvar_names(node: ast.AST, self: ast.arg=None) -> List[str]
sphinx/util/inspect.py
  L892 getdoc(obj: Any, attrgetter: Callable=safe_getattr, allow_inherited: bool=False, cls: Any=None, name: str=None) -> str
    called by: Documenter.filter_members, ClassDocumenter.get_doc, Documenter.get_doc
sphinx/ext/viewcode.py
  L48 _get_full_modname(app: Sphinx, modname: str, attribute: str) -> Optional[str]
    calls: get_full_modname
sphinx/writers/texinfo.py
  L1466 TexinfoTranslator.visit_desc_annotation(self, node: Element) -> None
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
sphinx/config.py
  L318 eval_config_file(filename: str, tags: Tags) -> Dict[str, Any]
sphinx/directives/__init__.py
  L145 ObjectDescription.run(self) -> List[Node]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
sphinx/jinja2glue.py
  [bridge] L106 warning(context: Dict, message: str, *args: Any, **kwargs: Any) -> str
    called by: Documenter.filter_members, Documenter.get_object_members, Documenter.generate
sphinx/testing/fixtures.py
  [bridge] L172 warning(app: SphinxTestApp) -> StringIO
    called by: Documenter.filter_members, Documenter.get_object_members, Documenter.generate
sphinx/ext/autodoc/directive.py
  [bridge] L74 DocumenterBridge.warn(self, msg: str) -> None
    called by: Documenter.add_content, ClassDocumenter.get_doc, Documenter.get_doc
sphinx/util/cfamily.py
  [bridge] L293 BaseParser.warn(self, msg: str) -> None
    called by: Documenter.add_content, ClassDocumenter.get_doc, Documenter.get_doc
sphinx/util/parallel.py
  [bridge] L53 SerialTasks.join(self) -> None
    called by: Documenter.filter_members, get_class_members, ModuleDocumenter.get_module_members
  [bridge] L105 ParallelTasks.join(self) -> None
    called by: Documenter.filter_members, get_class_members, ModuleDocumenter.get_module_members
sphinx/search/ja.py
  [bridge] L45 BaseSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, generate_autosummary_content, members_set_option
  [bridge] L65 MecabSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, generate_autosummary_content, members_set_option
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
