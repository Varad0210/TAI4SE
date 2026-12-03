# sphinx-doc__sphinx-8435 — C6_bm25_graph

| Field | Value |
|---|---|
| Gold file | `sphinx/ext/autodoc/__init__.py` |
| Gold in BM25 view | ✅ #4 of 35 files |
| View tokens | 3725 |
| SWE-agent hit@1 (`path_compatible`) | 0/3 |
| Pure 10k hit@1 | ✅ |

## Outcomes

| Run | hit@1 | Exit | Steps | Submitted (top 3) |
|---|---|---|---|---|
| Pure 10k (no harness) | ✅ | submitted | — | `sphinx/ext/autodoc/__init__.py`, `sphinx/util/inspect.py`, `sphinx/domains/python.py` (+7) |
| SWE-agent `none` | ❌ | context_overflow | 27 | — |
| SWE-agent `mask` | ❌ | step_limit | 30 | — |
| SWE-agent `custom` | ❌ | step_limit | 30 | — |

## Issue

````text
autodoc_type_aliases does not effect to variables and attributes
**Describe the bug**
autodoc_type_aliases does not effect to variables and attributes

**To Reproduce**

```
# example.py
from __future__ import annotations


#: blah blah blah
var: String


class MyString:
    "mystring"

    #: blah blah blah
    var: String
```
```
# index.rst
.. automodule:: example
   :members:
   :undoc-members:
```
```
# conf.py
autodoc_type_aliases = {
    'String': 'example.MyString'
}
```

**Expected behavior**
`autodoc_type_aliases` should be applied to `example.var` and `example.MyString.var`.

**Your project**
N/A

**Screenshots**
N/A

**Environment info**
- OS: Mac
- Python version: 3.9.0
- Sphinx version: HEAD of 3.x branch
- Sphinx extensions: sphinx.ext.autodoc
- Extra tools: Nothing

**Additional context**
N/A

````

## BM25 repository view (C6_bm25_graph)

`[#n]` = file rank (order of first appearance). `◀ GOLD` = the gold file.

```text
[#1] sphinx/application.py
  L926 Sphinx.add_js_file(self, filename: str, **kwargs: str) -> None
  L771 Sphinx.add_object_type(self, directivename: str, rolename: str, indextemplate: str='', parse_node: Callable=None, ref_nodeclass: 'Type[TextElement]'=None, objname: str='', doc_field_types: List=[], override: bool=False) -> None
  L618 Sphinx.add_directive(self, name: str, cls: 'Type[Directive]', override: bool=False) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
    called by: Sphinx.add_autodocumenter
  L1254 TemplateBridge.render_string(self, template: str, context: Dict) -> str
    called by: copy_asset_file
  L138 Sphinx.__init__(self, srcdir: str, confdir: Optional[str], outdir: str, doctreedir: str, buildername: str, confoverrides: Dict=None, status: IO=sys.stdout, warning: IO=sys.stderr, freshenv: bool=False, warningiserror: bool=False, tags: List[str]=None, verbosity: int=0, parallel: int=0, keep_going: bool=False) -> None
    calls: SerialTasks.join, ParallelTasks.join
  L1056 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
    calls: Sphinx.add_directive
    called by: setup [sphinx/ext/autodoc/__init__.py]
  L957 Sphinx.add_css_file(self, filename: str, **kwargs: str) -> None
  L486 Sphinx.add_config_value(self, name: str, default: Any, rebuild: Union[bool, str], types: Any=()) -> None
    called by: setup [sphinx/ext/autodoc/__init__.py]
  L1079 Sphinx.add_autodoc_attrgetter(self, typ: 'Type', getter: Callable[[Any, str, Any], Any]) -> None
  L404 Sphinx.require_sphinx(self, version: str) -> None
  L838 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: 'Type[TextElement]'=None, objname: str='', override: bool=False) -> None
  L910 Sphinx.add_post_transform(self, transform: 'Type[Transform]') -> None
[#2] doc/usage/extensions/example_google.py
  L132 example_generator(n)
  L261 ExampleClass.__special__(self)
  L280 ExampleClass._private(self)
  L232 ExampleClass.readwrite_property(self)
  L197 ExampleClass.__init__(self, param1, param2, param3)
  L45 function_with_types_in_docstring(param1, param2)
  L78 module_level_function(param1, param2=None, *args, **kwargs)
  L245 ExampleClass.example_method(self, param1, param2)
  L227 ExampleClass.readonly_property(self)
  L65 function_with_pep484_type_annotations(param1: int, param2: str) -> bool
[#3] doc/usage/extensions/example_numpy.py
  L165 example_generator(n)
  L320 ExampleClass.__special__(self)
  L339 ExampleClass._private(self)
  L285 ExampleClass.readwrite_property(self)
  L245 ExampleClass.__init__(self, param1, param2, param3)
  L80 function_with_pep484_type_annotations(param1: int, param2: str) -> bool
  L55 function_with_types_in_docstring(param1, param2)
  L101 module_level_function(param1, param2=None, *args, **kwargs)
  L298 ExampleClass.example_method(self, param1, param2)
  L280 ExampleClass.readonly_property(self)
[#4] sphinx/ext/autodoc/__init__.py  ◀ GOLD
  L1425 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]  ◀ GOLD
    calls: signature  ◀ GOLD
  L1887 MethodDocumenter.format_args(self, **kwargs: Any) -> str  ◀ GOLD
    calls: signature, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]  ◀ GOLD
  L1320 FunctionDocumenter.annotate_to_first_argument(self, func: Callable, typ: Type) -> None  ◀ GOLD
    calls: signature, warning [sphinx/jinja2glue.py]  ◀ GOLD
    called by: FunctionDocumenter.format_signature  ◀ GOLD
  L1255 FunctionDocumenter.format_args(self, **kwargs: Any) -> str  ◀ GOLD
    calls: signature, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]  ◀ GOLD
  L1980 MethodDocumenter.annotate_to_first_argument(self, func: Callable, typ: Type) -> None  ◀ GOLD
    calls: signature, warning [sphinx/jinja2glue.py]  ◀ GOLD
    called by: MethodDocumenter.format_signature  ◀ GOLD
  L1520 ClassDocumenter.format_signature(self, **kwargs: Any) -> str  ◀ GOLD
    calls: FunctionDocumenter.format_signature, MethodDocumenter.format_signature  ◀ GOLD
    called by: FunctionDocumenter.format_signature  ◀ GOLD
  L361 Documenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]  ◀ GOLD
  L1831 TypeVarDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> List[List[str]]  ◀ GOLD
    calls: AttributeDocumenter.get_doc  ◀ GOLD
    called by: AttributeDocumenter.get_doc  ◀ GOLD
  L2304 setup(app: Sphinx) -> Dict[str, Any]  ◀ GOLD
    calls: Sphinx.add_autodocumenter, Sphinx.add_config_value  ◀ GOLD
  L1822 TypeVarDocumenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any) -> bool  ◀ GOLD
  L1285 FunctionDocumenter.format_signature(self, **kwargs: Any) -> str  ◀ GOLD
    calls: FunctionDocumenter.annotate_to_first_argument, ClassDocumenter.format_signature  ◀ GOLD
    called by: ClassDocumenter.format_signature  ◀ GOLD
  L1842 TypeVarDocumenter.add_content(self, more_content: Any, no_docstring: bool=False) -> None  ◀ GOLD
    calls: SerialTasks.join, ParallelTasks.join  ◀ GOLD
    called by: Autosummary.get_items  ◀ GOLD
  L184 cut_lines(pre: int, post: int=0, what: str=None) -> Callable  ◀ GOLD
  L642 Documenter.filter_members(self, members: ObjectMembers, want_all: bool) -> List[Tuple[str, Any, bool]]  ◀ GOLD
    calls: SerialTasks.join, ParallelTasks.join  ◀ GOLD
    called by: Documenter.document_members  ◀ GOLD
  L1939 MethodDocumenter.format_signature(self, **kwargs: Any) -> str  ◀ GOLD
    calls: MethodDocumenter.annotate_to_first_argument, ClassDocumenter.format_signature  ◀ GOLD
    called by: ClassDocumenter.format_signature  ◀ GOLD
  L2133 AttributeDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> List[List[str]]  ◀ GOLD
    calls: TypeVarDocumenter.get_doc  ◀ GOLD
    called by: TypeVarDocumenter.get_doc  ◀ GOLD
  L1826 TypeVarDocumenter.add_directive_header(self, sig: str) -> None  ◀ GOLD
  L168 merge_members_option(options: Dict) -> None  ◀ GOLD
  L451 Documenter.format_args(self, **kwargs: Any) -> str  ◀ GOLD
  L101 members_set_option(arg: Any) -> Union[object, Set[str]]  ◀ GOLD
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split  ◀ GOLD
  L117 inherited_members_option(arg: Any) -> Union[object, Set[str]]  ◀ GOLD
  L2296 migrate_autodoc_member_order(app: Sphinx, config: Config) -> None  ◀ GOLD
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]  ◀ GOLD
  L110 exclude_members_option(arg: Any) -> Union[object, Set[str]]  ◀ GOLD
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split  ◀ GOLD
  L91 members_option(arg: Any) -> Union[object, List[str]]  ◀ GOLD
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split  ◀ GOLD
  L784 Documenter.document_members(self, all_members: bool=False) -> None  ◀ GOLD
    calls: Documenter.filter_members, SerialTasks.join, ParallelTasks.join  ◀ GOLD
  L153 merge_special_members_option(options: Dict) -> None  ◀ GOLD
  L1209 DocstringSignatureMixin.format_signature(self, **kwargs: Any) -> str  ◀ GOLD
    calls: ClassDocumenter.format_signature, FunctionDocumenter.format_signature  ◀ GOLD
    called by: ClassDocumenter.format_signature  ◀ GOLD
  L554 Documenter.process_doc(self, docstrings: List[List[str]]) -> Iterator[str]  ◀ GOLD
[#5] sphinx/util/inspect.py
  L455 signature(subject: Callable, bound_method: bool=False, follow_wrapped: bool=None, type_aliases: Dict={}) -> inspect.Signature
    called by: ClassDocumenter._get_signature, MethodDocumenter.format_args, FunctionDocumenter.annotate_to_first_argument
[#6] sphinx/ext/napoleon/__init__.py
  L393 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L343 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
[#7] sphinx/cmd/quickstart.py
  L206 ask_user(d: Dict) -> None
    calls: SerialTasks.join, ParallelTasks.join
[#8] sphinx/util/pycompat.py
  L32 convert_with_2to3(filepath: str) -> str
[#9] sphinx/ext/inheritance_diagram.py
  L162 InheritanceGraph._class_info(self, classes: List[Any], show_builtins: bool, private_bases: bool, parts: int, aliases: Dict[str, str], top_classes: List[Any]) -> List[Tuple[str, str, List[str], str]]
    calls: InheritanceGraph.class_name, SearchLanguage.split
    called by: InheritanceGraph.__init__
  L221 InheritanceGraph.class_name(self, cls: Any, parts: int=0, aliases: Dict[str, str]=None) -> str
    calls: SerialTasks.join, ParallelTasks.join
    called by: InheritanceGraph._class_info
  L139 InheritanceGraph.__init__(self, class_names: List[str], currmodule: str, show_builtins: bool=False, private_bases: bool=False, parts: int=0, aliases: Dict[str, str]=None, top_classes: List[Any]=[]) -> None
    calls: InheritanceGraph._class_info
[#10] sphinx/builders/__init__.py
  L164 Builder.get_outdated_docs(self) -> Union[str, Iterable[str]]
[#11] sphinx/ext/autodoc/importer.py
  L139 get_module_members(module: Any) -> List[Tuple[str, Any]]
  L183 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]
    calls: SerialTasks.join, ParallelTasks.join
[#12] sphinx/domains/python.py
  L81 type_to_xref(text: str, env: BuildEnvironment=None) -> addnodes.pending_xref
[#13] sphinx/util/cfamily.py
  L392 BaseParser._parse_attribute(self) -> Optional[ASTAttribute]
[#14] sphinx/util/fileutil.py
  L25 copy_asset_file(source: str, destination: str, context: Dict=None, renderer: 'BaseRenderer'=None) -> None
    calls: TemplateBridge.render_string, SerialTasks.join, ParallelTasks.join
[#15] sphinx/util/typing.py
  L60 is_system_TypeVar(typ: Any) -> bool
  L255 stringify(annotation: Any) -> str
[#16] sphinx/ext/autodoc/type_comment.py
  L136 setup(app: Sphinx) -> Dict[str, Any]
  L25 not_suppressed(argtypes: List[ast.AST]=[]) -> bool
[#17] sphinx/config.py
  L464 check_master_doc(app: 'Sphinx', env: 'BuildEnvironment', added: Set[str], changed: Set[str], removed: Set[str]) -> Set[str]
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
[#18] sphinx/util/nodes.py
  L442 _make_id(string: str) -> str
    calls: SerialTasks.join, ParallelTasks.join, SearchLanguage.split
  L328 nested_parse_with_titles(state: Any, content: StringList, node: Node) -> str
    called by: parse_generated_content
[#19] sphinx/ext/autodoc/mock.py
  L61 _MockObject.__call__(self, *args: Any, **kwargs: Any) -> Any
  L107 MockLoader.exec_module(self, module: ModuleType) -> None
[#20] sphinx/ext/autodoc/typehints.py
  L40 merge_typehints(app: Sphinx, domain: str, objtype: str, contentnode: Element) -> None
    calls: SerialTasks.join, ParallelTasks.join
[#21] sphinx/search/__init__.py
  L97 SearchLanguage.stem(self, word: str) -> str
  [bridge] L89 SearchLanguage.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
[#22] sphinx/util/rst.py
  L101 append_epilog(content: StringList, epilog: str) -> None
[#23] sphinx/ext/autodoc/directive.py
  L92 parse_generated_content(state: RSTState, content: StringList, documenter: Documenter) -> List[Node]
    calls: nested_parse_with_titles
[#24] sphinx/ext/autosummary/__init__.py
  L185 get_documenter(app: Sphinx, obj: Any, parent: Any) -> 'Type[Documenter]'
  L312 Autosummary.get_items(self, names: List[str]) -> List[Tuple[str, str, str, str]]
    calls: ClassDocumenter.format_signature, FunctionDocumenter.format_signature, TypeVarDocumenter.add_content
[#25] sphinx/domains/c.py
  L3314 CMemberObject.display_object_type(self) -> str
  L2312 DefinitionParser._parse_unary_expression(self) -> ASTExpression
[#26] sphinx/util/stemmer/porter.py
  L383 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
[#27] sphinx/domains/cpp.py
  L5028 DefinitionParser._parse_postfix_expression(self) -> ASTPostfixExpr
    called by: DefinitionParser._parse_unary_expression [sphinx/domains/cpp.py]
  L5177 DefinitionParser._parse_unary_expression(self) -> ASTExpression
    calls: DefinitionParser._parse_postfix_expression
[#28] sphinx/util/__init__.py
  L238 save_traceback(app: 'Sphinx') -> str
    calls: SerialTasks.join, ParallelTasks.join
  L463 force_decode(string: str, encoding: str) -> str
  L602 split_full_qualified_name(name: str) -> Tuple[str, str]
    calls: SerialTasks.join, ParallelTasks.join, SearchLanguage.split
[#29] sphinx/util/inventory.py
  L148 InventoryFile.dump(cls, filename: str, env: 'BuildEnvironment', builder: 'Builder') -> None
    calls: SerialTasks.join, ParallelTasks.join
[#30] sphinx/registry.py
  L55 SphinxComponentRegistry.__init__(self) -> None
[#31] sphinx/util/jsdump.py
  L35 encode_string(s: str) -> str
[#32] sphinx/util/parallel.py
  [bridge] L53 SerialTasks.join(self) -> None
    called by: ClassDocumenter.format_signature, ask_user, FunctionDocumenter.format_signature
  [bridge] L105 ParallelTasks.join(self) -> None
    called by: ClassDocumenter.format_signature, ask_user, FunctionDocumenter.format_signature
[#33] sphinx/jinja2glue.py
  [bridge] L106 warning(context: Dict, message: str, *args: Any, **kwargs: Any) -> str
    called by: MethodDocumenter.format_args, FunctionDocumenter.annotate_to_first_argument, FunctionDocumenter.format_args
[#34] sphinx/testing/fixtures.py
  [bridge] L172 warning(app: SphinxTestApp) -> StringIO
    called by: MethodDocumenter.format_args, FunctionDocumenter.annotate_to_first_argument, FunctionDocumenter.format_args
[#35] sphinx/search/ja.py
  [bridge] L45 BaseSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
  [bridge] L65 MecabSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
  [bridge] L135 JanomeSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
  [bridge] L424 DefaultSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
  [bridge] L535 SearchJapanese.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
```

## Pure 10k model response

```text
REASONING: The issue is related to the autodoc_type_aliases feature in Sphinx, which is used to map type aliases to their actual types. However, the provided code snippet shows that the autodoc_type_aliases dictionary is not being applied correctly to variables and attributes. This suggests that there might be a problem with how the autodoc_type_aliases dictionary is being processed or used within the Sphinx codebase.

FILES:
sphinx/ext/autodoc/__init__.py
sphinx/util/inspect.py
sphinx/domains/python.py
sphinx/domains/c.py
sphinx/domains/cpp.py
sphinx/util/nodes.py
sphinx/util/typing.py
sphinx/ext/autodoc/type_comment.py
sphinx/config.py
sphinx/util/fileutil.py
sphinx/util/rst.py
sphinx/ext/autodoc/directive.py
sphinx/ext/autosummary/__init__.py
sphinx/domains/cpp.py
sphinx/util/stemmer/porter.py
sphinx/domains/c.py
sphinx/util/parallel.py
sphinx/jinja2glue.py
sphinx/testing/fixtures.py
sphinx/search/__init__.py
sphinx/search/ja.py
sphinx/util/jsdump.py
sphinx/registry.py
sphinx/util/__init__.py
```

<details><summary>Full first user prompt (SWE-agent, verbatim)</summary>

````text
<uploaded_files>
/testbed
</uploaded_files>
The repository is in the directory /testbed. Read the following issue:

<issue>
autodoc_type_aliases does not effect to variables and attributes
**Describe the bug**
autodoc_type_aliases does not effect to variables and attributes

**To Reproduce**

```
# example.py
from __future__ import annotations


#: blah blah blah
var: String


class MyString:
    "mystring"

    #: blah blah blah
    var: String
```
```
# index.rst
.. automodule:: example
   :members:
   :undoc-members:
```
```
# conf.py
autodoc_type_aliases = {
    'String': 'example.MyString'
}
```

**Expected behavior**
`autodoc_type_aliases` should be applied to `example.var` and `example.MyString.var`.

**Your project**
N/A

**Screenshots**
N/A

**Environment info**
- OS: Mac
- Python version: 3.9.0
- Sphinx version: HEAD of 3.x branch
- Sphinx extensions: sphinx.ext.autodoc
- Extra tools: Nothing

**Additional context**
N/A

</issue>

To help you, here is a compressed view of the repository. It was made automatically before you started, and it can be incomplete:

<repository_view>
sphinx/application.py
  L926 Sphinx.add_js_file(self, filename: str, **kwargs: str) -> None
  L771 Sphinx.add_object_type(self, directivename: str, rolename: str, indextemplate: str='', parse_node: Callable=None, ref_nodeclass: 'Type[TextElement]'=None, objname: str='', doc_field_types: List=[], override: bool=False) -> None
  L618 Sphinx.add_directive(self, name: str, cls: 'Type[Directive]', override: bool=False) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
    called by: Sphinx.add_autodocumenter
  L1254 TemplateBridge.render_string(self, template: str, context: Dict) -> str
    called by: copy_asset_file
  L138 Sphinx.__init__(self, srcdir: str, confdir: Optional[str], outdir: str, doctreedir: str, buildername: str, confoverrides: Dict=None, status: IO=sys.stdout, warning: IO=sys.stderr, freshenv: bool=False, warningiserror: bool=False, tags: List[str]=None, verbosity: int=0, parallel: int=0, keep_going: bool=False) -> None
    calls: SerialTasks.join, ParallelTasks.join
  L1056 Sphinx.add_autodocumenter(self, cls: Any, override: bool=False) -> None
    calls: Sphinx.add_directive
    called by: setup [sphinx/ext/autodoc/__init__.py]
  L957 Sphinx.add_css_file(self, filename: str, **kwargs: str) -> None
  L486 Sphinx.add_config_value(self, name: str, default: Any, rebuild: Union[bool, str], types: Any=()) -> None
    called by: setup [sphinx/ext/autodoc/__init__.py]
  L1079 Sphinx.add_autodoc_attrgetter(self, typ: 'Type', getter: Callable[[Any, str, Any], Any]) -> None
  L404 Sphinx.require_sphinx(self, version: str) -> None
  L838 Sphinx.add_crossref_type(self, directivename: str, rolename: str, indextemplate: str='', ref_nodeclass: 'Type[TextElement]'=None, objname: str='', override: bool=False) -> None
  L910 Sphinx.add_post_transform(self, transform: 'Type[Transform]') -> None
doc/usage/extensions/example_google.py
  L132 example_generator(n)
  L261 ExampleClass.__special__(self)
  L280 ExampleClass._private(self)
  L232 ExampleClass.readwrite_property(self)
  L197 ExampleClass.__init__(self, param1, param2, param3)
  L45 function_with_types_in_docstring(param1, param2)
  L78 module_level_function(param1, param2=None, *args, **kwargs)
  L245 ExampleClass.example_method(self, param1, param2)
  L227 ExampleClass.readonly_property(self)
  L65 function_with_pep484_type_annotations(param1: int, param2: str) -> bool
doc/usage/extensions/example_numpy.py
  L165 example_generator(n)
  L320 ExampleClass.__special__(self)
  L339 ExampleClass._private(self)
  L285 ExampleClass.readwrite_property(self)
  L245 ExampleClass.__init__(self, param1, param2, param3)
  L80 function_with_pep484_type_annotations(param1: int, param2: str) -> bool
  L55 function_with_types_in_docstring(param1, param2)
  L101 module_level_function(param1, param2=None, *args, **kwargs)
  L298 ExampleClass.example_method(self, param1, param2)
  L280 ExampleClass.readonly_property(self)
sphinx/ext/autodoc/__init__.py
  L1425 ClassDocumenter._get_signature(self) -> Tuple[Optional[Any], Optional[str], Optional[Signature]]
    calls: signature
  L1887 MethodDocumenter.format_args(self, **kwargs: Any) -> str
    calls: signature, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L1320 FunctionDocumenter.annotate_to_first_argument(self, func: Callable, typ: Type) -> None
    calls: signature, warning [sphinx/jinja2glue.py]
    called by: FunctionDocumenter.format_signature
  L1255 FunctionDocumenter.format_args(self, **kwargs: Any) -> str
    calls: signature, warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L1980 MethodDocumenter.annotate_to_first_argument(self, func: Callable, typ: Type) -> None
    calls: signature, warning [sphinx/jinja2glue.py]
    called by: MethodDocumenter.format_signature
  L1520 ClassDocumenter.format_signature(self, **kwargs: Any) -> str
    calls: FunctionDocumenter.format_signature, MethodDocumenter.format_signature
    called by: FunctionDocumenter.format_signature
  L361 Documenter.resolve_name(self, modname: str, parents: Any, path: str, base: Any) -> Tuple[str, List[str]]
  L1831 TypeVarDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> List[List[str]]
    calls: AttributeDocumenter.get_doc
    called by: AttributeDocumenter.get_doc
  L2304 setup(app: Sphinx) -> Dict[str, Any]
    calls: Sphinx.add_autodocumenter, Sphinx.add_config_value
  L1822 TypeVarDocumenter.can_document_member(cls, member: Any, membername: str, isattr: bool, parent: Any) -> bool
  L1285 FunctionDocumenter.format_signature(self, **kwargs: Any) -> str
    calls: FunctionDocumenter.annotate_to_first_argument, ClassDocumenter.format_signature
    called by: ClassDocumenter.format_signature
  L1842 TypeVarDocumenter.add_content(self, more_content: Any, no_docstring: bool=False) -> None
    calls: SerialTasks.join, ParallelTasks.join
    called by: Autosummary.get_items
  L184 cut_lines(pre: int, post: int=0, what: str=None) -> Callable
  L642 Documenter.filter_members(self, members: ObjectMembers, want_all: bool) -> List[Tuple[str, Any, bool]]
    calls: SerialTasks.join, ParallelTasks.join
    called by: Documenter.document_members
  L1939 MethodDocumenter.format_signature(self, **kwargs: Any) -> str
    calls: MethodDocumenter.annotate_to_first_argument, ClassDocumenter.format_signature
    called by: ClassDocumenter.format_signature
  L2133 AttributeDocumenter.get_doc(self, encoding: str=None, ignore: int=None) -> List[List[str]]
    calls: TypeVarDocumenter.get_doc
    called by: TypeVarDocumenter.get_doc
  L1826 TypeVarDocumenter.add_directive_header(self, sig: str) -> None
  L168 merge_members_option(options: Dict) -> None
  L451 Documenter.format_args(self, **kwargs: Any) -> str
  L101 members_set_option(arg: Any) -> Union[object, Set[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L117 inherited_members_option(arg: Any) -> Union[object, Set[str]]
  L2296 migrate_autodoc_member_order(app: Sphinx, config: Config) -> None
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
  L110 exclude_members_option(arg: Any) -> Union[object, Set[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L91 members_option(arg: Any) -> Union[object, List[str]]
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L784 Documenter.document_members(self, all_members: bool=False) -> None
    calls: Documenter.filter_members, SerialTasks.join, ParallelTasks.join
  L153 merge_special_members_option(options: Dict) -> None
  L1209 DocstringSignatureMixin.format_signature(self, **kwargs: Any) -> str
    calls: ClassDocumenter.format_signature, FunctionDocumenter.format_signature
    called by: ClassDocumenter.format_signature
  L554 Documenter.process_doc(self, docstrings: List[List[str]]) -> Iterator[str]
sphinx/util/inspect.py
  L455 signature(subject: Callable, bound_method: bool=False, follow_wrapped: bool=None, type_aliases: Dict={}) -> inspect.Signature
    called by: ClassDocumenter._get_signature, MethodDocumenter.format_args, FunctionDocumenter.annotate_to_first_argument
sphinx/ext/napoleon/__init__.py
  L393 _skip_member(app: Sphinx, what: str, name: str, obj: Any, skip: bool, options: Any) -> bool
    calls: SearchLanguage.split, BaseSplitter.split, MecabSplitter.split
  L343 _process_docstring(app: Sphinx, what: str, name: str, obj: Any, options: Any, lines: List[str]) -> None
sphinx/cmd/quickstart.py
  L206 ask_user(d: Dict) -> None
    calls: SerialTasks.join, ParallelTasks.join
sphinx/util/pycompat.py
  L32 convert_with_2to3(filepath: str) -> str
sphinx/ext/inheritance_diagram.py
  L162 InheritanceGraph._class_info(self, classes: List[Any], show_builtins: bool, private_bases: bool, parts: int, aliases: Dict[str, str], top_classes: List[Any]) -> List[Tuple[str, str, List[str], str]]
    calls: InheritanceGraph.class_name, SearchLanguage.split
    called by: InheritanceGraph.__init__
  L221 InheritanceGraph.class_name(self, cls: Any, parts: int=0, aliases: Dict[str, str]=None) -> str
    calls: SerialTasks.join, ParallelTasks.join
    called by: InheritanceGraph._class_info
  L139 InheritanceGraph.__init__(self, class_names: List[str], currmodule: str, show_builtins: bool=False, private_bases: bool=False, parts: int=0, aliases: Dict[str, str]=None, top_classes: List[Any]=[]) -> None
    calls: InheritanceGraph._class_info
sphinx/builders/__init__.py
  L164 Builder.get_outdated_docs(self) -> Union[str, Iterable[str]]
sphinx/ext/autodoc/importer.py
  L139 get_module_members(module: Any) -> List[Tuple[str, Any]]
  L183 get_object_members(subject: Any, objpath: List[str], attrgetter: Callable, analyzer: ModuleAnalyzer=None) -> Dict[str, Attribute]
    calls: SerialTasks.join, ParallelTasks.join
sphinx/domains/python.py
  L81 type_to_xref(text: str, env: BuildEnvironment=None) -> addnodes.pending_xref
sphinx/util/cfamily.py
  L392 BaseParser._parse_attribute(self) -> Optional[ASTAttribute]
sphinx/util/fileutil.py
  L25 copy_asset_file(source: str, destination: str, context: Dict=None, renderer: 'BaseRenderer'=None) -> None
    calls: TemplateBridge.render_string, SerialTasks.join, ParallelTasks.join
sphinx/util/typing.py
  L60 is_system_TypeVar(typ: Any) -> bool
  L255 stringify(annotation: Any) -> str
sphinx/ext/autodoc/type_comment.py
  L136 setup(app: Sphinx) -> Dict[str, Any]
  L25 not_suppressed(argtypes: List[ast.AST]=[]) -> bool
sphinx/config.py
  L464 check_master_doc(app: 'Sphinx', env: 'BuildEnvironment', added: Set[str], changed: Set[str], removed: Set[str]) -> Set[str]
    calls: warning [sphinx/jinja2glue.py], warning [sphinx/testing/fixtures.py]
sphinx/util/nodes.py
  L442 _make_id(string: str) -> str
    calls: SerialTasks.join, ParallelTasks.join, SearchLanguage.split
  L328 nested_parse_with_titles(state: Any, content: StringList, node: Node) -> str
    called by: parse_generated_content
sphinx/ext/autodoc/mock.py
  L61 _MockObject.__call__(self, *args: Any, **kwargs: Any) -> Any
  L107 MockLoader.exec_module(self, module: ModuleType) -> None
sphinx/ext/autodoc/typehints.py
  L40 merge_typehints(app: Sphinx, domain: str, objtype: str, contentnode: Element) -> None
    calls: SerialTasks.join, ParallelTasks.join
sphinx/search/__init__.py
  L97 SearchLanguage.stem(self, word: str) -> str
  [bridge] L89 SearchLanguage.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
sphinx/util/rst.py
  L101 append_epilog(content: StringList, epilog: str) -> None
sphinx/ext/autodoc/directive.py
  L92 parse_generated_content(state: RSTState, content: StringList, documenter: Documenter) -> List[Node]
    calls: nested_parse_with_titles
sphinx/ext/autosummary/__init__.py
  L185 get_documenter(app: Sphinx, obj: Any, parent: Any) -> 'Type[Documenter]'
  L312 Autosummary.get_items(self, names: List[str]) -> List[Tuple[str, str, str, str]]
    calls: ClassDocumenter.format_signature, FunctionDocumenter.format_signature, TypeVarDocumenter.add_content
sphinx/domains/c.py
  L3314 CMemberObject.display_object_type(self) -> str
  L2312 DefinitionParser._parse_unary_expression(self) -> ASTExpression
sphinx/util/stemmer/porter.py
  L383 PorterStemmer.stem(self, p: str, i: int, j: int) -> str
sphinx/domains/cpp.py
  L5028 DefinitionParser._parse_postfix_expression(self) -> ASTPostfixExpr
    called by: DefinitionParser._parse_unary_expression [sphinx/domains/cpp.py]
  L5177 DefinitionParser._parse_unary_expression(self) -> ASTExpression
    calls: DefinitionParser._parse_postfix_expression
sphinx/util/__init__.py
  L238 save_traceback(app: 'Sphinx') -> str
    calls: SerialTasks.join, ParallelTasks.join
  L463 force_decode(string: str, encoding: str) -> str
  L602 split_full_qualified_name(name: str) -> Tuple[str, str]
    calls: SerialTasks.join, ParallelTasks.join, SearchLanguage.split
sphinx/util/inventory.py
  L148 InventoryFile.dump(cls, filename: str, env: 'BuildEnvironment', builder: 'Builder') -> None
    calls: SerialTasks.join, ParallelTasks.join
sphinx/registry.py
  L55 SphinxComponentRegistry.__init__(self) -> None
sphinx/util/jsdump.py
  L35 encode_string(s: str) -> str
sphinx/util/parallel.py
  [bridge] L53 SerialTasks.join(self) -> None
    called by: ClassDocumenter.format_signature, ask_user, FunctionDocumenter.format_signature
  [bridge] L105 ParallelTasks.join(self) -> None
    called by: ClassDocumenter.format_signature, ask_user, FunctionDocumenter.format_signature
sphinx/jinja2glue.py
  [bridge] L106 warning(context: Dict, message: str, *args: Any, **kwargs: Any) -> str
    called by: MethodDocumenter.format_args, FunctionDocumenter.annotate_to_first_argument, FunctionDocumenter.format_args
sphinx/testing/fixtures.py
  [bridge] L172 warning(app: SphinxTestApp) -> StringIO
    called by: MethodDocumenter.format_args, FunctionDocumenter.annotate_to_first_argument, FunctionDocumenter.format_args
sphinx/search/ja.py
  [bridge] L45 BaseSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
  [bridge] L65 MecabSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
  [bridge] L135 JanomeSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
  [bridge] L424 DefaultSplitter.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
  [bridge] L535 SearchJapanese.split(self, input: str) -> List[str]
    called by: _skip_member, InheritanceGraph._class_info, InheritanceGraph.class_name
</repository_view>

Your task: find the source file (not a test file) that must be changed to fix this issue.
1. Search and read the code that is related to the issue.
2. When you are confident, call submit_localization with a ranked list of at most 10 file paths, most likely first. Use paths relative to /testbed.
Do not try to fix the issue. Do not create or edit files. You must call submit_localization to finish.
````

</details>
