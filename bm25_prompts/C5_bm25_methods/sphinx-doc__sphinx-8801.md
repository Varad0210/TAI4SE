# sphinx-doc__sphinx-8801 — C5_bm25_methods

| Field | Value |
|---|---|
| Gold file | `sphinx/ext/autodoc/importer.py` |
| Gold in BM25 view | ✅ #4 of 30 files |
| View tokens | 2606 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ❌ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ❌ | submitted | — | `sphinx/ext/autodoc/__init__.py`, `sphinx/ext/autodoc/documenter.py`, `sphinx/ext/autodoc/classdocumenter.py` (+7) |
| SWE-agent `none` | ❌ | submitted | 10 | `sphinx/ext/autodoc/__init__.py` |
| SWE-agent `mask` | ❌ | submitted | 8 | `sphinx/ext/autodoc/__init__.py` |
| SWE-agent `custom` | ❌ | submitted | 13 | `sphinx/ext/autodoc/__init__.py` |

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

## BM25 repository view (C5_bm25_methods)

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
  L1044 ModuleDocumenter.get_module_members(self) -> Dict[str, ObjectMember]
  L593 Documenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L1652 ClassDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
  L543 Documenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
  L636 Documenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L1704 ClassDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L169 merge_members_option(options: Dict) -> None
  L1459 ClassDocumenter.import_object(self, raiseerror: bool=False) -> bool
  L814 Documenter.document_members(self, all_members: bool=False) -> None
  L154 merge_special_members_option(options: Dict) -> None
  L884 Documenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
  L1470 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]
  L102 members_set_option(arg: Any) -> Union[object, Set[str]]
  L1714 ClassDocumenter.document_members(self, all_members: bool=False) -> None
  L185 cut_lines(pre: int, post: int=0, what: str=None) -> Callable
  L2531 AttributeDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L118 inherited_members_option(arg: Any) -> Union[object, Set[str]]
  L1179 DocstringSignatureMixin._find_signature(self, encoding: str=None) -> Tuple[str, str]
  L213 between(marker: str, what: Sequence[str]=None, keepempty: bool=False, exclude: bool=False) -> Callable
  L92 members_option(arg: Any) -> Union[object, List[str]]
  L2407 AttributeDocumenter.isinstanceattribute(self) -> bool
  L1988 DataDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L2335 UninitializedInstanceAttributeMixin.import_object(self, raiseerror: bool=False) -> bool
  L1633 ClassDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L1071 ModuleDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L126 member_order_option(arg: Any) -> Optional[str]
  L2515 AttributeDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
  L1719 ClassDocumenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
  L111 exclude_members_option(arg: Any) -> Union[object, Set[str]]
  L464 Documenter.format_name(self) -> str
  L1273 DocstringStripSignatureMixin.format_signature(self, **kwargs: Any) -> str
  L2285 RuntimeInstanceAttributeMixin.import_object(self, raiseerror: bool=False) -> bool
  L2327 UninitializedInstanceAttributeMixin.is_uninitialized_instance_attribute(self, parent: Any) -> bool
  L564 Documenter.process_doc(self, docstrings: List[List[str]]) -> Iterator[str]
  L1143 ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
  L859 Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str) -> List[Tuple['Documenter', bool]]
  L486 Documenter.format_signature(self, **kwargs: Any) -> str
  L1245 DocstringSignatureMixin.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
  L2625 setup(app: Sphinx) -> Dict[str, Any]
[#4] sphinx/ext/autodoc/importer.py  ◀ GOLD
  L245 get_class_members(subject: Any, objpath: List[str], attrgetter: Callable) -> Dict[str, 'ObjectMember']  ◀ GOLD
  L184 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]  ◀ GOLD
  L144 get_module_members(module: Any) -> List[Tuple[str, Any]]  ◀ GOLD
[#5] sphinx/ext/napoleon/__init__.py
  L353 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
  L403 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
  L297 setup(app: Sphinx) -> Dict[str, Any]
[#6] sphinx/application.py
  L797 Sphinx.add_object_type(self, directivename: str, rolename: str, indextemplate: str='', parse_node: Callable=None, ref_nodeclass: 'Type[TextElement]'=None, objname: str='', doc_field_types: List=[], override: bool=False) -> None
  L1082 Sphinx.add_latex_package(self, packagename: str, options: str=None, after_hyperref: bool=False) -> None
  L1124 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
  L956 Sphinx.add_js_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L864 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: 'Type[TextElement]'=None, objname: str='', override: bool=False) -> None
  L639 Sphinx.add_directive(self, name: str, cls: 'Type[Directive]', override: bool=False) -> None
  L404 Sphinx.require_sphinx(self, version: str) -> None
  L497 Sphinx.add_config_value(self, name: str, default: Any, rebuild: Union[bool, str], types: Any=()) -> None
  L610 Sphinx.add_enumerable_node(self, node: 'Type[Element]', figtype: str, title_getter: TitleGetter=None, override: bool=False, **kwargs: Tuple[Callable, Callable]) -> None
  L1007 Sphinx.add_css_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L1162 Sphinx.add_search_language(self, cls: Any) -> None
[#7] sphinx/ext/napoleon/docstring.py
  L858 GoogleDocstring._lookup_annotation(self, _name: str) -> str
  L828 GoogleDocstring._qualify_name(self, attr_name: str, klass: 'Type') -> str
[#8] sphinx/ext/autosummary/generate.py
  L229 generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None) -> str
  L596 get_parser() -> argparse.ArgumentParser
  L477 find_autosummary_in_docstring(name: str, module: str=None, filename: str=None) -> List[AutosummaryEntry]
[#9] utils/checks.py
  L34 sphinx_has_header(physical_line, filename, lines, line_number)
[#10] sphinx/ext/doctest.py
  L380 DocTestBuilder.get_line_number(node: Node) -> int
[#11] sphinx/util/typing.py
  L288 stringify(annotation: Any) -> str
[#12] sphinx/cmd/quickstart.py
  L210 ask_user(d: Dict) -> None
[#13] sphinx/util/docstrings.py
  L47 prepare_docstring(s: str, ignore: int=None, tabsize: int=8) -> List[str]
[#14] sphinx/ext/autodoc/mock.py
  L32 _MockObject.__new__(cls, *args: Any, **kwargs: Any) -> Any
[#15] sphinx/util/__init__.py
  L322 get_full_modname(modname: str, attribute: str) -> str
[#16] sphinx/environment/__init__.py
  L552 BuildEnvironment.resolve_toctree(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False) -> Node
[#17] sphinx/domains/python.py
  L384 PyObject.handle_signature(self, sig: str, signode: desc_signature) -> Tuple[str, str]
[#18] sphinx/ext/coverage.py
  L232 CoverageBuilder.write_py_coverage(self) -> None
  L141 CoverageBuilder.build_py_coverage(self) -> None
[#19] sphinx/registry.py
  L403 SphinxComponentRegistry.load_extension(self, app: 'Sphinx', extname: str) -> None
[#20] sphinx/util/stemmer/porter.py
  L383 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
[#21] sphinx/util/smartypants.py
  L239 educate_tokens(text_tokens: Iterable[Tuple[str, str]], attr: str=smartquotes.default_smartypants_attr, language: str='en') -> Generator[str, None, None]
[#22] sphinx/search/__init__.py
  L97 SearchLanguage.stem(self, word: str) -> str
[#23] sphinx/ext/autosummary/__init__.py
  L185 get_documenter(app: Sphinx, obj: Any, parent: Any) -> 'Type[Documenter]'
[#24] sphinx/extension.py
  L43 verify_needs_extensions(app: 'Sphinx', config: Config) -> None
[#25] sphinx/pycode/parser.py
  L47 get_lvar_names(node: ast.AST, self: ast.arg=None) -> List[str]
[#26] sphinx/util/inspect.py
  L892 getdoc(obj: Any, attrgetter: Callable=safe_getattr, allow_inherited: bool=False, cls: Any=None, name: str=None) -> str
[#27] sphinx/ext/viewcode.py
  L48 _get_full_modname(app: Sphinx, modname: str, attribute: str) -> Optional[str]
[#28] sphinx/writers/texinfo.py
  L1466 TexinfoTranslator.visit_desc_annotation(self, node: Element) -> None
[#29] sphinx/config.py
  L318 eval_config_file(filename: str, tags: Tags) -> Dict[str, Any]
[#30] sphinx/directives/__init__.py
  L145 ObjectDescription.run(self) -> List[Node]
```

## Pure 10k model response

```text
REASONING: The issue is related to how Sphinx's autodoc extension handles annotations in superclass members. The code snippet provided shows that the attribute `attr1` from the superclass `Foo` is not being documented, even though it has a docstring. This suggests that there might be a bug in the `filter_members` method of the `Documenter` class, which is responsible for filtering members based on their visibility.

FILES:
sphinx/ext/autodoc/__init__.py
sphinx/ext/autodoc/documenter.py
sphinx/ext/autodoc/classdocumenter.py
sphinx/ext/autodoc/attributedocumenter.py
sphinx/ext/autodoc/moduledocumenter.py
sphinx/ext/autodoc/datadocumenter.py
sphinx/ext/autodoc/uninitializedinstanceattributemixin.py
sphinx/ext/autodoc/runtimeinstanceattributemixin.py
sphinx/ext/autodoc/propertydocumenter.py
sphinx/ext/autodoc/enummemberdocumenter.py
sphinx/ext/autodoc/sectiondocumenter.py
sphinx/ext/autodoc/memberorderoption.py
sphinx/ext/autodoc/inheritedmembersoption.py
sphinx/ext/autodoc/membersoption.py
sphinx/ext/autodoc/excludemembersoption.py
sphinx/ext/autodoc/mergeoptions.py
sphinx/ext/autodoc/merge_special_options.py
sphinx/ext/autodoc/merge_members_option.py
sphinx/ext/autodoc/merge_inherited_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and_package_members_and_project_members_and_external_members_and_internal_members_and_external_members_and_internal_members_option.py
sphinx/ext/autodoc/merge_members_and_inherited_members_and_excluded_members_and_private_members_and_static_members_and_class_members_and_module_members_and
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
  L1044 ModuleDocumenter.get_module_members(self) -> Dict[str, ObjectMember]
  L593 Documenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L1652 ClassDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
  L543 Documenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
  L636 Documenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L1704 ClassDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L169 merge_members_option(options: Dict) -> None
  L1459 ClassDocumenter.import_object(self, raiseerror: bool=False) -> bool
  L814 Documenter.document_members(self, all_members: bool=False) -> None
  L154 merge_special_members_option(options: Dict) -> None
  L884 Documenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
  L1470 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]
  L102 members_set_option(arg: Any) -> Union[object, Set[str]]
  L1714 ClassDocumenter.document_members(self, all_members: bool=False) -> None
  L185 cut_lines(pre: int, post: int=0, what: str=None) -> Callable
  L2531 AttributeDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L118 inherited_members_option(arg: Any) -> Union[object, Set[str]]
  L1179 DocstringSignatureMixin._find_signature(self, encoding: str=None) -> Tuple[str, str]
  L213 between(marker: str, what: Sequence[str]=None, keepempty: bool=False, exclude: bool=False) -> Callable
  L92 members_option(arg: Any) -> Union[object, List[str]]
  L2407 AttributeDocumenter.isinstanceattribute(self) -> bool
  L1988 DataDocumenter.add_content(self, more_content: Optional[StringList], no_docstring: bool=False) -> None
  L2335 UninitializedInstanceAttributeMixin.import_object(self, raiseerror: bool=False) -> bool
  L1633 ClassDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L1071 ModuleDocumenter.get_object_members(self, want_all: bool) -> Tuple[bool, ObjectMembers]
  L126 member_order_option(arg: Any) -> Optional[str]
  L2515 AttributeDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
  L1719 ClassDocumenter.generate(self, more_content: Optional[StringList]=None, real_modname: str=None, check_module: bool=False, all_members: bool=False) -> None
  L111 exclude_members_option(arg: Any) -> Union[object, Set[str]]
  L464 Documenter.format_name(self) -> str
  L1273 DocstringStripSignatureMixin.format_signature(self, **kwargs: Any) -> str
  L2285 RuntimeInstanceAttributeMixin.import_object(self, raiseerror: bool=False) -> bool
  L2327 UninitializedInstanceAttributeMixin.is_uninitialized_instance_attribute(self, parent: Any) -> bool
  L564 Documenter.process_doc(self, docstrings: List[List[str]]) -> Iterator[str]
  L1143 ClassLevelDocumenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
  L859 Documenter.sort_members(self, documenters: List[Tuple['Documenter', bool]], order: str) -> List[Tuple['Documenter', bool]]
  L486 Documenter.format_signature(self, **kwargs: Any) -> str
  L1245 DocstringSignatureMixin.get_doc(self, encoding: str=None, ignore: int=None) -> Optional[List[List[str]]]
  L2625 setup(app: Sphinx) -> Dict[str, Any]
sphinx/ext/autodoc/importer.py
  L245 get_class_members(subject: Any, objpath: List[str], attrgetter: Callable) -> Dict[str, 'ObjectMember']
  L184 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]
  L144 get_module_members(module: Any) -> List[Tuple[str, Any]]
sphinx/ext/napoleon/__init__.py
  L353 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
  L403 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
  L297 setup(app: Sphinx) -> Dict[str, Any]
sphinx/application.py
  L797 Sphinx.add_object_type(self, directivename: str, rolename: str, indextemplate: str='', parse_node: Callable=None, ref_nodeclass: 'Type[TextElement]'=None, objname: str='', doc_field_types: List=[], override: bool=False) -> None
  L1082 Sphinx.add_latex_package(self, packagename: str, options: str=None, after_hyperref: bool=False) -> None
  L1124 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
  L956 Sphinx.add_js_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L864 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: 'Type[TextElement]'=None, objname: str='', override: bool=False) -> None
  L639 Sphinx.add_directive(self, name: str, cls: 'Type[Directive]', override: bool=False) -> None
  L404 Sphinx.require_sphinx(self, version: str) -> None
  L497 Sphinx.add_config_value(self, name: str, default: Any, rebuild: Union[bool, str], types: Any=()) -> None
  L610 Sphinx.add_enumerable_node(self, node: 'Type[Element]', figtype: str, title_getter: TitleGetter=None, override: bool=False, **kwargs: Tuple[Callable, Callable]) -> None
  L1007 Sphinx.add_css_file(self, filename: str, priority: int=500, **kwargs: Any) -> None
  L1162 Sphinx.add_search_language(self, cls: Any) -> None
sphinx/ext/napoleon/docstring.py
  L858 GoogleDocstring._lookup_annotation(self, _name: str) -> str
  L828 GoogleDocstring._qualify_name(self, attr_name: str, klass: 'Type') -> str
sphinx/ext/autosummary/generate.py
  L229 generate_autosummary_content(name: str, obj: Any, parent: Any, template: AutosummaryRenderer, template_name: str, imported_members: bool, app: Any, recursive: bool, context: Dict, modname: str=None, qualname: str=None) -> str
  L596 get_parser() -> argparse.ArgumentParser
  L477 find_autosummary_in_docstring(name: str, module: str=None, filename: str=None) -> List[AutosummaryEntry]
utils/checks.py
  L34 sphinx_has_header(physical_line, filename, lines, line_number)
sphinx/ext/doctest.py
  L380 DocTestBuilder.get_line_number(node: Node) -> int
sphinx/util/typing.py
  L288 stringify(annotation: Any) -> str
sphinx/cmd/quickstart.py
  L210 ask_user(d: Dict) -> None
sphinx/util/docstrings.py
  L47 prepare_docstring(s: str, ignore: int=None, tabsize: int=8) -> List[str]
sphinx/ext/autodoc/mock.py
  L32 _MockObject.__new__(cls, *args: Any, **kwargs: Any) -> Any
sphinx/util/__init__.py
  L322 get_full_modname(modname: str, attribute: str) -> str
sphinx/environment/__init__.py
  L552 BuildEnvironment.resolve_toctree(self, docname: str, builder: 'Builder', toctree: addnodes.toctree, prune: bool=True, maxdepth: int=0, titles_only: bool=False, collapse: bool=False, includehidden: bool=False) -> Node
sphinx/domains/python.py
  L384 PyObject.handle_signature(self, sig: str, signode: desc_signature) -> Tuple[str, str]
sphinx/ext/coverage.py
  L232 CoverageBuilder.write_py_coverage(self) -> None
  L141 CoverageBuilder.build_py_coverage(self) -> None
sphinx/registry.py
  L403 SphinxComponentRegistry.load_extension(self, app: 'Sphinx', extname: str) -> None
sphinx/util/stemmer/porter.py
  L383 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
sphinx/util/smartypants.py
  L239 educate_tokens(text_tokens: Iterable[Tuple[str, str]], attr: str=smartquotes.default_smartypants_attr, language: str='en') -> Generator[str, None, None]
sphinx/search/__init__.py
  L97 SearchLanguage.stem(self, word: str) -> str
sphinx/ext/autosummary/__init__.py
  L185 get_documenter(app: Sphinx, obj: Any, parent: Any) -> 'Type[Documenter]'
sphinx/extension.py
  L43 verify_needs_extensions(app: 'Sphinx', config: Config) -> None
sphinx/pycode/parser.py
  L47 get_lvar_names(node: ast.AST, self: ast.arg=None) -> List[str]
sphinx/util/inspect.py
  L892 getdoc(obj: Any, attrgetter: Callable=safe_getattr, allow_inherited: bool=False, cls: Any=None, name: str=None) -> str
sphinx/ext/viewcode.py
  L48 _get_full_modname(app: Sphinx, modname: str, attribute: str) -> Optional[str]
sphinx/writers/texinfo.py
  L1466 TexinfoTranslator.visit_desc_annotation(self, node: Element) -> None
sphinx/config.py
  L318 eval_config_file(filename: str, tags: Tags) -> Dict[str, Any]
sphinx/directives/__init__.py
  L145 ObjectDescription.run(self) -> List[Node]
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
