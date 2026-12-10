# Complete Sonar way rule index

Use every applicable rule from this fixed snapshot. Read `../sonar-guidance.md` before applying rules or examples.

Each rule key links to a Markdown file with the complete description, so no script is needed to read it. With Python, run `python3 scripts/sonar_rules.py show RULE_KEY` from the skill directory; add `--format json` for the exact exported fields and HTML. Repeated section names retain their contexts.

The `Applies to` column is a heuristic based on the rule name: a rule that names React, WordPress, AWS, Angular or Mocha targets that technology only. Read the full description before skipping a rule.

## Contents

- [css.json](#cssjson)
- [html.json](#htmljson)
- [js.json](#jsjson)
- [php.json](#phpjson)

## css.json

[Original export](exports/css.json) — 24 rules.

| Rule key | Name | Type | Severity | Applies to | Context variants |
| --- | --- | --- | --- | --- | --- |
| [css:S1116](rules/css/S1116.md) | Extra semicolons should be removed | CODE_SMELL | MINOR | Any code in this language | — |
| [css:S1128](rules/css/S1128.md) | Duplicate imports should be removed | CODE_SMELL | MINOR | Any code in this language | — |
| [css:S125](rules/css/S125.md) | Sections of code should not be commented out | CODE_SMELL | MAJOR | Any code in this language | — |
| [css:S4647](rules/css/S4647.md) | Color definitions should be valid | BUG | BLOCKER | Any code in this language | — |
| [css:S4648](rules/css/S4648.md) | Duplicated font names should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [css:S4649](rules/css/S4649.md) | Font declarations should contain at least one generic font family | BUG | MAJOR | Any code in this language | — |
| [css:S4650](rules/css/S4650.md) | "calc" operands should be correctly spaced | BUG | BLOCKER | Any code in this language | — |
| [css:S4651](rules/css/S4651.md) | "linear-gradient" directions should be valid | BUG | CRITICAL | Any code in this language | — |
| [css:S4652](rules/css/S4652.md) | Strings should not contain new lines | CODE_SMELL | MAJOR | Any code in this language | — |
| [css:S4653](rules/css/S4653.md) | Units should be valid | BUG | BLOCKER | Any code in this language | — |
| [css:S4654](rules/css/S4654.md) | CSS properties should be valid | BUG | BLOCKER | Any code in this language | — |
| [css:S4655](rules/css/S4655.md) | "!important" should not be used on "keyframes" | BUG | MAJOR | Any code in this language | — |
| [css:S4656](rules/css/S4656.md) | Properties should not be duplicated | BUG | MAJOR | Any code in this language | — |
| [css:S4657](rules/css/S4657.md) | Shorthand properties that override related longhand properties should be avoided | BUG | CRITICAL | Any code in this language | — |
| [css:S4658](rules/css/S4658.md) | Empty blocks should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [css:S4659](rules/css/S4659.md) | Pseudo-class selectors should be valid | BUG | MAJOR | Any code in this language | — |
| [css:S4660](rules/css/S4660.md) | Pseudo-element selectors should be valid | BUG | MAJOR | Any code in this language | — |
| [css:S4661](rules/css/S4661.md) | Media features should be valid | BUG | MAJOR | Any code in this language | — |
| [css:S4662](rules/css/S4662.md) | "at-rules" should be valid | BUG | MAJOR | Any code in this language | — |
| [css:S4663](rules/css/S4663.md) | Multi-line comments should not be empty | CODE_SMELL | MINOR | Any code in this language | — |
| [css:S4666](rules/css/S4666.md) | Selectors should not be duplicated | CODE_SMELL | MAJOR | Any code in this language | — |
| [css:S4667](rules/css/S4667.md) | CSS files should not be empty | CODE_SMELL | MAJOR | Any code in this language | — |
| [css:S4668](rules/css/S4668.md) | Single line comment syntax should not be used | BUG | BLOCKER | Any code in this language | — |
| [css:S4670](rules/css/S4670.md) | Selectors should be known | BUG | CRITICAL | Any code in this language | — |

## html.json

[Original export](exports/html.json) — 49 rules.

| Rule key | Name | Type | Severity | Applies to | Context variants |
| --- | --- | --- | --- | --- | --- |
| [Web:AvoidCommentedOutCodeCheck](rules/web/AvoidCommentedOutCodeCheck.md) | Sections of code should not be commented out | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:DoctypePresenceCheck](rules/web/DoctypePresenceCheck.md) | "&lt;!DOCTYPE&gt;" declarations should appear before "&lt;html&gt;" tags | BUG | MAJOR | Any code in this language | — |
| [Web:FlashUsesBothObjectAndEmbedCheck](rules/web/FlashUsesBothObjectAndEmbedCheck.md) | Flash animations should be embedded using both "&lt;object&gt;" and "&lt;embed&gt;" | BUG | MINOR | Any code in this language | — |
| [Web:FrameWithoutTitleCheck](rules/web/FrameWithoutTitleCheck.md) | "&lt;frames&gt;" should have a "title" attribute | BUG | MINOR | Any code in this language | — |
| [Web:ImgWithoutAltCheck](rules/web/ImgWithoutAltCheck.md) | Image, area and button with image elements should have an "alt" attribute | CODE_SMELL | MINOR | Any code in this language | — |
| [Web:ItemTagNotWithinContainerTagCheck](rules/web/ItemTagNotWithinContainerTagCheck.md) | "&lt;li&gt;" and "&lt;dt&gt;" item tags should be in "&lt;ul&gt;", "&lt;ol&gt;" or "&lt;dl&gt;" container tags | BUG | MINOR | Any code in this language | — |
| [Web:MetaRefreshCheck](rules/web/MetaRefreshCheck.md) | Meta tags should not be used to refresh or redirect | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:MouseEventWithoutKeyboardEquivalentCheck](rules/web/MouseEventWithoutKeyboardEquivalentCheck.md) | Mouse events should have corresponding keyboard events | BUG | MINOR | Any code in this language | — |
| [Web:PageWithoutTitleCheck](rules/web/PageWithoutTitleCheck.md) | "&lt;title&gt;" should be present in all pages | BUG | MAJOR | Any code in this language | — |
| [Web:S1134](rules/web/S1134.md) | Track uses of "FIXME" tags | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S1135](rules/web/S1135.md) | Track uses of "TODO" tags | CODE_SMELL | INFO | Any code in this language | — |
| [Web:S1827](rules/web/S1827.md) | Attributes deprecated in HTML5 should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S4084](rules/web/S4084.md) | Videos should have subtitles | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S4645](rules/web/S4645.md) | &lt;script&gt;...&lt;/script&gt; elements should not be nested | BUG | MAJOR | Any code in this language | — |
| [Web:S5148](rules/web/S5148.md) | Authorizing an opened window to access back to the originating window is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [Web:S5247](rules/web/S5247.md) | Disabling auto-escaping in template engines is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [Web:S5254](rules/web/S5254.md) | "&lt;html&gt;" element should have a language attribute | BUG | MAJOR | Any code in this language | — |
| [Web:S5255](rules/web/S5255.md) | "aria-label" or "aria-labelledby" attributes should be used to differentiate similar elements | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S5256](rules/web/S5256.md) | Tables should have headers | BUG | MAJOR | Any code in this language | — |
| [Web:S5257](rules/web/S5257.md) | HTML "&lt;table&gt;" should not be used for layout purposes | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S5258](rules/web/S5258.md) | Tables used for layout should not include semantic markup | BUG | CRITICAL | Any code in this language | — |
| [Web:S5260](rules/web/S5260.md) | Table cells should reference their headers | BUG | CRITICAL | Any code in this language | — |
| [Web:S5264](rules/web/S5264.md) | "&lt;object&gt;" tags should provide an alternative content | CODE_SMELL | MINOR | Any code in this language | — |
| [Web:S5725](rules/web/S5725.md) | Using remote artifacts without integrity checks is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [Web:S6793](rules/web/S6793.md) | ARIA properties in DOM elements should have valid values | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6807](rules/web/S6807.md) | DOM elements with ARIA roles should have the required properties | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6811](rules/web/S6811.md) | DOM elements with ARIA role should only have supported properties | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6819](rules/web/S6819.md) | Prefer tag over ARIA role | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6821](rules/web/S6821.md) | DOM elements with ARIA roles should have a valid non-abstract role | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6822](rules/web/S6822.md) | No redundant ARIA role | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6823](rules/web/S6823.md) | DOM elements with the `aria-activedescendant` property should be accessible via the tab key | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6824](rules/web/S6824.md) | No ARIA role or property for unsupported DOM elements | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6825](rules/web/S6825.md) | Focusable elements should not have "aria-hidden" attribute | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6827](rules/web/S6827.md) | Anchors should contain accessible content | CODE_SMELL | MINOR | Any code in this language | — |
| [Web:S6840](rules/web/S6840.md) | DOM elements should use the "autocomplete" attribute correctly | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6841](rules/web/S6841.md) | "tabIndex" values should be 0 or -1 | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6842](rules/web/S6842.md) | Non-interactive DOM elements should not have interactive ARIA roles | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6843](rules/web/S6843.md) | Interactive DOM elements should not have non-interactive ARIA roles | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6844](rules/web/S6844.md) | Anchor tags should not be used as buttons | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6845](rules/web/S6845.md) | Non-interactive DOM elements should not have the `tabIndex` property | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6846](rules/web/S6846.md) | DOM elements should not use the "accesskey" property | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6847](rules/web/S6847.md) | Non-interactive elements shouldn't have event handlers | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6848](rules/web/S6848.md) | Non-interactive DOM elements should not have an interactive handler | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6850](rules/web/S6850.md) | Heading elements should have accessible content | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6851](rules/web/S6851.md) | Images should have a non-redundant alternate description | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6852](rules/web/S6852.md) | Elements with an interactive role should support focus | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:S6853](rules/web/S6853.md) | Label elements should have a text label and an associated control | CODE_SMELL | MAJOR | Any code in this language | — |
| [Web:TableHeaderHasIdOrScopeCheck](rules/web/TableHeaderHasIdOrScopeCheck.md) | "&lt;th&gt;" tags should have "id" or "scope" attributes | BUG | MAJOR | Any code in this language | — |
| [Web:UnsupportedTagsInHtml5Check](rules/web/UnsupportedTagsInHtml5Check.md) | Elements deprecated in HTML5 should not be used | BUG | MAJOR | Any code in this language | — |

## js.json

[Original export](exports/js.json) — 315 rules.

| Rule key | Name | Type | Severity | Applies to | Context variants |
| --- | --- | --- | --- | --- | --- |
| [javascript:S101](rules/javascript/S101.md) | Class names should comply with a naming convention | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1068](rules/javascript/S1068.md) | Unused private class members should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S107](rules/javascript/S107.md) | Functions should not have too many parameters | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1077](rules/javascript/S1077.md) | Image, area, button with image and object elements should have an alternative text | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S108](rules/javascript/S108.md) | Nested blocks of code should not be left empty | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1082](rules/javascript/S1082.md) | Mouse events should have corresponding keyboard events | BUG | MINOR | Any code in this language | JSX |
| [javascript:S1090](rules/javascript/S1090.md) | iFrames must have a title | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1119](rules/javascript/S1119.md) | Labels should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1121](rules/javascript/S1121.md) | Assignments should not be made from within sub-expressions | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1125](rules/javascript/S1125.md) | Boolean literals should not be used in comparisons | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1126](rules/javascript/S1126.md) | Return of boolean expressions should not be wrapped into an "if-then-else" statement | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1128](rules/javascript/S1128.md) | Unnecessary imports should be removed | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1134](rules/javascript/S1134.md) | Track uses of "FIXME" tags | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1135](rules/javascript/S1135.md) | Track uses of "TODO" tags | CODE_SMELL | INFO | Any code in this language | — |
| [javascript:S1143](rules/javascript/S1143.md) | Jump statements should not occur in "finally" blocks | BUG | CRITICAL | Any code in this language | — |
| [javascript:S1186](rules/javascript/S1186.md) | Functions should not be empty | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S1199](rules/javascript/S1199.md) | Nested code blocks should not be used | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1219](rules/javascript/S1219.md) | "switch" statements should not contain non-case labels | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S1226](rules/javascript/S1226.md) | Initial values of parameters, caught exceptions, and loop variables should not be ignored | BUG | MINOR | Any code in this language | — |
| [javascript:S125](rules/javascript/S125.md) | Sections of code should not be commented out | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1264](rules/javascript/S1264.md) | A "while" loop should be used instead of a "for" loop | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S128](rules/javascript/S128.md) | Switch cases should end with an unconditional "break" statement | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S1301](rules/javascript/S1301.md) | "if" statements should be preferred over "switch" when simpler | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1313](rules/javascript/S1313.md) | Using hardcoded IP addresses is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S1314](rules/javascript/S1314.md) | Octal values should not be used | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S1321](rules/javascript/S1321.md) | "with" statements should not be used | BUG | MINOR | Any code in this language | — |
| [javascript:S1439](rules/javascript/S1439.md) | Only "while", "do", "for" and "switch" statements should be labelled | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1472](rules/javascript/S1472.md) | Function call arguments should not start on new lines | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1479](rules/javascript/S1479.md) | "switch" statements should not have too many "case" clauses | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1481](rules/javascript/S1481.md) | Unused local variables and functions should be removed | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1515](rules/javascript/S1515.md) | Functions should not be defined inside loops | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1516](rules/javascript/S1516.md) | Multiline string literals should not be used | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1523](rules/javascript/S1523.md) | Dynamically executing code is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [javascript:S1527](rules/javascript/S1527.md) | Future reserved words should not be used as identifiers | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S1529](rules/javascript/S1529.md) | Bitwise operators should not be used in boolean contexts | BUG | MAJOR | Any code in this language | — |
| [javascript:S1533](rules/javascript/S1533.md) | Wrapper objects should not be used for primitive types | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1534](rules/javascript/S1534.md) | Member names should not be duplicated within a class or object literal | BUG | MAJOR | Any code in this language | — |
| [javascript:S1536](rules/javascript/S1536.md) | Function argument names should be unique | BUG | MAJOR | Any code in this language | — |
| [javascript:S1607](rules/javascript/S1607.md) | Tests should not be skipped without providing a reason | CODE_SMELL | MAJOR | Any code in this language | Mocha, Node.js, Jest, Jasmine |
| [javascript:S1656](rules/javascript/S1656.md) | Variables should not be self-assigned | BUG | MAJOR | Any code in this language | — |
| [javascript:S1751](rules/javascript/S1751.md) | Loops with at most one iteration should be refactored | BUG | MAJOR | Any code in this language | — |
| [javascript:S1763](rules/javascript/S1763.md) | All code should be reachable | BUG | MAJOR | Any code in this language | — |
| [javascript:S1764](rules/javascript/S1764.md) | Identical expressions should not be used on both sides of a binary operator | BUG | MAJOR | Any code in this language | — |
| [javascript:S1788](rules/javascript/S1788.md) | Function parameters with default values should be last | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1848](rules/javascript/S1848.md) | Objects should not be created to be dropped immediately without being used | BUG | MAJOR | Any code in this language | — |
| [javascript:S1854](rules/javascript/S1854.md) | Unused assignments should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1862](rules/javascript/S1862.md) | "if/else if" chains and "switch" cases should not have the same condition | BUG | MAJOR | Any code in this language | — |
| [javascript:S1871](rules/javascript/S1871.md) | Two branches in a conditional structure should not have exactly the same implementation | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S1874](rules/javascript/S1874.md) | Deprecated APIs should not be used | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1940](rules/javascript/S1940.md) | Boolean checks should not be inverted | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S1994](rules/javascript/S1994.md) | "for" loop increment clauses should modify the loops' counters | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S2004](rules/javascript/S2004.md) | Functions should not be nested too deeply | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S2068](rules/javascript/S2068.md) | Hard-coded passwords are security-sensitive | SECURITY_HOTSPOT | BLOCKER | Any code in this language | — |
| [javascript:S2077](rules/javascript/S2077.md) | Formatting SQL queries is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S2092](rules/javascript/S2092.md) | Creating cookies without the "secure" flag is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S2094](rules/javascript/S2094.md) | Classes should not be empty | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S2123](rules/javascript/S2123.md) | Values should not be uselessly incremented | BUG | MAJOR | Any code in this language | — |
| [javascript:S2137](rules/javascript/S2137.md) | Special identifiers should not be bound or assigned | BUG | MAJOR | Any code in this language | — |
| [javascript:S2187](rules/javascript/S2187.md) | Test files should contain at least one test case | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S2189](rules/javascript/S2189.md) | Loops should not be infinite | BUG | BLOCKER | Any code in this language | — |
| [javascript:S2201](rules/javascript/S2201.md) | Return values from functions without side effects should not be ignored | BUG | MAJOR | Any code in this language | — |
| [javascript:S2234](rules/javascript/S2234.md) | Parameters should be passed in the correct order | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2245](rules/javascript/S2245.md) | Using pseudorandom number generators (PRNGs) is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [javascript:S2251](rules/javascript/S2251.md) | A "for" loop update clause should move the counter in the right direction | BUG | MAJOR | Any code in this language | — |
| [javascript:S2259](rules/javascript/S2259.md) | Properties of variables with "null" or "undefined" values should not be accessed | BUG | MAJOR | Any code in this language | — |
| [javascript:S2301](rules/javascript/S2301.md) | Methods should not contain selector parameters | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2310](rules/javascript/S2310.md) | Loop counters should not be assigned within the loop body | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2392](rules/javascript/S2392.md) | Variables should be used in the blocks where they are declared | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2430](rules/javascript/S2430.md) | Constructor names should start with an upper case letter | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S2432](rules/javascript/S2432.md) | Setters should not return values | BUG | MAJOR | Any code in this language | — |
| [javascript:S2486](rules/javascript/S2486.md) | Exceptions should not be ignored | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S2589](rules/javascript/S2589.md) | Boolean expressions should not be gratuitous | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2598](rules/javascript/S2598.md) | File uploads should be restricted | VULNERABILITY | CRITICAL | Any code in this language | Multer, Formidable |
| [javascript:S2612](rules/javascript/S2612.md) | Setting loose POSIX file permissions is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S2639](rules/javascript/S2639.md) | Empty character classes should not be used | BUG | MAJOR | Any code in this language | — |
| [javascript:S2681](rules/javascript/S2681.md) | Multiline blocks should be enclosed in curly braces | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2685](rules/javascript/S2685.md) | "arguments.caller" and "arguments.callee" should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2688](rules/javascript/S2688.md) | "NaN" should not be used in comparisons | BUG | MAJOR | Any code in this language | — |
| [javascript:S2692](rules/javascript/S2692.md) | "indexOf" checks should not be for positive numbers | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2699](rules/javascript/S2699.md) | Tests should include assertions | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S2703](rules/javascript/S2703.md) | Variables should be declared explicitly | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S2737](rules/javascript/S2737.md) | "catch" clauses should do more than rethrow | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S2755](rules/javascript/S2755.md) | XML parsers should not be vulnerable to XXE attacks | VULNERABILITY | BLOCKER | Any code in this language | libxmljs |
| [javascript:S2757](rules/javascript/S2757.md) | Non-existent operators '=+', '=-' and '=!' should not be used | BUG | MAJOR | Any code in this language | — |
| [javascript:S2814](rules/javascript/S2814.md) | Variables and functions should not be redeclared | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2819](rules/javascript/S2819.md) | Origins should be verified during cross-origin communications | VULNERABILITY | CRITICAL | Any code in this language | — |
| [javascript:S2870](rules/javascript/S2870.md) | "delete" should not be used on arrays | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S2871](rules/javascript/S2871.md) | "Array.prototype.sort()" and "Array.prototype.toSorted()" should use a compare function | BUG | CRITICAL | Any code in this language | — |
| [javascript:S2970](rules/javascript/S2970.md) | Assertions should be complete | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S2990](rules/javascript/S2990.md) | The global "this" object should not be used | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S2999](rules/javascript/S2999.md) | "new" should only be used with functions and classes | BUG | MAJOR | Any code in this language | — |
| [javascript:S3001](rules/javascript/S3001.md) | "delete" should be used only with object properties | BUG | MINOR | Any code in this language | — |
| [javascript:S3330](rules/javascript/S3330.md) | Creating cookies without the "HttpOnly" flag is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S3358](rules/javascript/S3358.md) | Ternary operators should not be nested | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S3403](rules/javascript/S3403.md) | Strict equality operators should not be used with dissimilar types | BUG | MAJOR | Any code in this language | — |
| [javascript:S3415](rules/javascript/S3415.md) | Assertion arguments should be passed in the correct order | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S3500](rules/javascript/S3500.md) | "const" variables should not be reassigned | BUG | MAJOR | Any code in this language | — |
| [javascript:S3504](rules/javascript/S3504.md) | Variables should be declared with "let" or "const" | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S3516](rules/javascript/S3516.md) | Function returns should not be invariant | CODE_SMELL | BLOCKER | Any code in this language | — |
| [javascript:S3531](rules/javascript/S3531.md) | Generators should explicitly "yield" a value | BUG | MAJOR | Any code in this language | — |
| [javascript:S3579](rules/javascript/S3579.md) | Array indexes should be numeric | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S3616](rules/javascript/S3616.md) | Comma and logical OR operators should not be used in switch cases | BUG | MAJOR | Any code in this language | — |
| [javascript:S3626](rules/javascript/S3626.md) | Jump statements should not be redundant | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S3686](rules/javascript/S3686.md) | Functions should be called consistently with or without "new" | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S3696](rules/javascript/S3696.md) | Literals should not be thrown | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S3699](rules/javascript/S3699.md) | The return value of void functions should not be used | BUG | MAJOR | Any code in this language | — |
| [javascript:S3735](rules/javascript/S3735.md) | "void" should not be used | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S3776](rules/javascript/S3776.md) | Cognitive Complexity of functions should not be too high | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S3782](rules/javascript/S3782.md) | Arguments to built-in functions should match documented types | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S3785](rules/javascript/S3785.md) | "in" should not be used with primitive types | BUG | CRITICAL | Any code in this language | — |
| [javascript:S3796](rules/javascript/S3796.md) | Callbacks of array methods should have return statements | BUG | BLOCKER | Any code in this language | — |
| [javascript:S3799](rules/javascript/S3799.md) | Destructuring patterns should not be empty | BUG | MAJOR | Any code in this language | — |
| [javascript:S3800](rules/javascript/S3800.md) | Functions should always return the same type | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S3812](rules/javascript/S3812.md) | Parentheses should be used when negating "in" and "instanceof" operations | BUG | CRITICAL | Any code in this language | — |
| [javascript:S3834](rules/javascript/S3834.md) | "new" operator should not be used with Symbol and BigInt | BUG | CRITICAL | Any code in this language | — |
| [javascript:S3854](rules/javascript/S3854.md) | "super()" should be invoked appropriately | BUG | CRITICAL | Any code in this language | — |
| [javascript:S3863](rules/javascript/S3863.md) | Imports from the same module should be merged | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S3923](rules/javascript/S3923.md) | All branches in a conditional structure should not have exactly the same implementation | BUG | MAJOR | Any code in this language | — |
| [javascript:S3972](rules/javascript/S3972.md) | Conditionals should start on new lines | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S3981](rules/javascript/S3981.md) | Collection size and array length comparisons should make sense | BUG | MAJOR | Any code in this language | — |
| [javascript:S3984](rules/javascript/S3984.md) | Errors should not be created without being thrown | BUG | MAJOR | Any code in this language | — |
| [javascript:S4030](rules/javascript/S4030.md) | Collection contents should be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S4036](rules/javascript/S4036.md) | Searching OS commands in PATH is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S4043](rules/javascript/S4043.md) | Array-mutating methods should not be used misleadingly | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S4084](rules/javascript/S4084.md) | Media elements should have captions | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S4123](rules/javascript/S4123.md) | "await" should only be used with promises | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S4125](rules/javascript/S4125.md) | "typeof" expressions should only be compared to valid values | BUG | CRITICAL | Any code in this language | — |
| [javascript:S4138](rules/javascript/S4138.md) | "for of" should be used with Iterables | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S4140](rules/javascript/S4140.md) | Sparse arrays should not be created with extra commas | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S4143](rules/javascript/S4143.md) | Collection elements should not be replaced unconditionally | BUG | MAJOR | Any code in this language | — |
| [javascript:S4144](rules/javascript/S4144.md) | Functions should not have identical implementations | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S4158](rules/javascript/S4158.md) | Empty collections should not be accessed or iterated | BUG | MINOR | Any code in this language | — |
| [javascript:S4165](rules/javascript/S4165.md) | Assignments should not be redundant | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S4275](rules/javascript/S4275.md) | Getters and setters should access the expected fields | BUG | CRITICAL | Any code in this language | — |
| [javascript:S4423](rules/javascript/S4423.md) | Weak SSL/TLS protocols should not be used | VULNERABILITY | CRITICAL | Any code in this language | Node.js, AWS CDK |
| [javascript:S4426](rules/javascript/S4426.md) | Cryptographic keys should be robust | VULNERABILITY | CRITICAL | Any code in this language | Node.js |
| [javascript:S4502](rules/javascript/S4502.md) | Disabling CSRF protections is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [javascript:S4507](rules/javascript/S4507.md) | Delivering code in production with debug features activated is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S4524](rules/javascript/S4524.md) | "default" clauses should be last | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S4619](rules/javascript/S4619.md) | "in" should not be used on arrays | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S4624](rules/javascript/S4624.md) | Template literals should not be nested | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S4634](rules/javascript/S4634.md) | Shorthand promises should be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S4721](rules/javascript/S4721.md) | Using shell interpreter when executing OS commands is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S4790](rules/javascript/S4790.md) | Using weak hashing algorithms is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [javascript:S4822](rules/javascript/S4822.md) | Promise rejections should not be caught by "try" blocks | BUG | MAJOR | Any code in this language | — |
| [javascript:S4830](rules/javascript/S4830.md) | Server certificates should be verified during SSL/TLS connections | VULNERABILITY | CRITICAL | Any code in this language | Node.js, Request |
| [javascript:S5042](rules/javascript/S5042.md) | Expanding archive files without controlling resource consumption is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [javascript:S5122](rules/javascript/S5122.md) | Having a permissive Cross-Origin Resource Sharing policy is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5148](rules/javascript/S5148.md) | Authorizing an opened window to access back to the originating window is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5247](rules/javascript/S5247.md) | Disabling auto-escaping in template engines is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S5254](rules/javascript/S5254.md) | HTML elements should have a valid language attribute | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S5256](rules/javascript/S5256.md) | Tables should have headers | BUG | MAJOR | Any code in this language | — |
| [javascript:S5257](rules/javascript/S5257.md) | HTML "&lt;table&gt;" should not be used for layout purposes | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S5260](rules/javascript/S5260.md) | Table cells should reference their headers | BUG | CRITICAL | Any code in this language | — |
| [javascript:S5264](rules/javascript/S5264.md) | "&lt;object&gt;" tags should provide an alternative content | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S5332](rules/javascript/S5332.md) | Using clear-text protocols is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [javascript:S5443](rules/javascript/S5443.md) | Using publicly writable directories is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [javascript:S5527](rules/javascript/S5527.md) | Server hostnames should be verified during SSL/TLS connections | VULNERABILITY | CRITICAL | Any code in this language | Node.js |
| [javascript:S5542](rules/javascript/S5542.md) | Encryption algorithms should be used with secure mode and padding scheme | VULNERABILITY | CRITICAL | Any code in this language | Node.js |
| [javascript:S5547](rules/javascript/S5547.md) | Cipher algorithms should be robust | VULNERABILITY | CRITICAL | Any code in this language | Node.js |
| [javascript:S5604](rules/javascript/S5604.md) | Using intrusive permissions is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S5659](rules/javascript/S5659.md) | JWT should be signed and verified with strong cipher algorithms | VULNERABILITY | CRITICAL | Any code in this language | jsonwebtoken |
| [javascript:S5689](rules/javascript/S5689.md) | Disclosing fingerprints from web application technologies is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5691](rules/javascript/S5691.md) | Statically serving hidden files is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S5693](rules/javascript/S5693.md) | Allowing requests with excessive content length is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S5725](rules/javascript/S5725.md) | Using remote artifacts without integrity checks is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5728](rules/javascript/S5728.md) | Disabling content security policy fetch directives is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5730](rules/javascript/S5730.md) | Allowing mixed-content is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5732](rules/javascript/S5732.md) | Disabling content security policy frame-ancestors directive is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5734](rules/javascript/S5734.md) | Allowing browsers to sniff MIME types is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5736](rules/javascript/S5736.md) | Disabling strict HTTP no-referrer policy is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5739](rules/javascript/S5739.md) | Disabling Strict-Transport-Security policy is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5757](rules/javascript/S5757.md) | Allowing confidential information to be logged is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5759](rules/javascript/S5759.md) | Forwarding client IP address is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [javascript:S5842](rules/javascript/S5842.md) | Repeated patterns in regular expressions should not match the empty string | BUG | MINOR | Any code in this language | — |
| [javascript:S5843](rules/javascript/S5843.md) | Regular expressions should not be too complicated | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S5850](rules/javascript/S5850.md) | Alternatives in regular expressions should be grouped when used with anchors | BUG | MAJOR | Any code in this language | — |
| [javascript:S5852](rules/javascript/S5852.md) | Using slow regular expressions is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [javascript:S5856](rules/javascript/S5856.md) | Regular expressions should be syntactically valid | BUG | CRITICAL | Any code in this language | — |
| [javascript:S5860](rules/javascript/S5860.md) | Names of regular expressions named groups should be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S5863](rules/javascript/S5863.md) | Assertions should not be given twice the same argument | BUG | MAJOR | Any code in this language | — |
| [javascript:S5868](rules/javascript/S5868.md) | Unicode Grapheme Clusters should be avoided inside regex character classes | BUG | MAJOR | Any code in this language | — |
| [javascript:S5869](rules/javascript/S5869.md) | Character classes in regular expressions should not contain the same character twice | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S5876](rules/javascript/S5876.md) | A new session should be created during user authentication | VULNERABILITY | CRITICAL | Any code in this language | Passport |
| [javascript:S5958](rules/javascript/S5958.md) | Tests should check which exception is thrown | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S5973](rules/javascript/S5973.md) | Tests should be stable | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6019](rules/javascript/S6019.md) | Reluctant quantifiers in regular expressions should be followed by an expression that can't match the empty string | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6035](rules/javascript/S6035.md) | Single-character alternations in regular expressions should be replaced with character classes | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6079](rules/javascript/S6079.md) | Tests should not execute any code after "done()" is called | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S6080](rules/javascript/S6080.md) | Disabling Mocha timeouts should be explicit | BUG | MAJOR | Mocha code only | — |
| [javascript:S6092](rules/javascript/S6092.md) | Chai assertions should have only one reason to succeed | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6249](rules/javascript/S6249.md) | Authorizing HTTP communications with S3 buckets is security-sensitive | SECURITY_HOTSPOT | CRITICAL | AWS CDK code only | — |
| [javascript:S6252](rules/javascript/S6252.md) | Disabling versioning of S3 buckets is security-sensitive | SECURITY_HOTSPOT | MINOR | AWS CDK code only | — |
| [javascript:S6265](rules/javascript/S6265.md) | Granting access to S3 buckets to all or authenticated users is security-sensitive | SECURITY_HOTSPOT | BLOCKER | AWS CDK code only | — |
| [javascript:S6268](rules/javascript/S6268.md) | Disabling Angular built-in sanitization is security-sensitive | SECURITY_HOTSPOT | BLOCKER | Angular code only | — |
| [javascript:S6270](rules/javascript/S6270.md) | Policies authorizing public access to resources are security-sensitive | SECURITY_HOTSPOT | BLOCKER | Any code in this language | — |
| [javascript:S6275](rules/javascript/S6275.md) | Using unencrypted EBS volumes is security-sensitive | SECURITY_HOTSPOT | MAJOR | AWS CDK code only | — |
| [javascript:S6281](rules/javascript/S6281.md) | Allowing public ACLs or policies on a S3 bucket is security-sensitive | SECURITY_HOTSPOT | CRITICAL | AWS CDK code only | — |
| [javascript:S6302](rules/javascript/S6302.md) | Policies granting all privileges are security-sensitive | SECURITY_HOTSPOT | BLOCKER | Any code in this language | — |
| [javascript:S6303](rules/javascript/S6303.md) | Using unencrypted RDS DB resources is security-sensitive | SECURITY_HOTSPOT | MAJOR | AWS CDK code only | — |
| [javascript:S6308](rules/javascript/S6308.md) | Using unencrypted Elasticsearch domains is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S6317](rules/javascript/S6317.md) | AWS IAM policies should limit the scope of permissions given | VULNERABILITY | CRITICAL | AWS CDK code only | AWS CDK |
| [javascript:S6319](rules/javascript/S6319.md) | Using unencrypted SageMaker notebook instances is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [javascript:S6321](rules/javascript/S6321.md) | Administration services access should be restricted to specific IP addresses | VULNERABILITY | MINOR | Any code in this language | — |
| [javascript:S6323](rules/javascript/S6323.md) | Alternation in regular expressions should not contain empty alternatives | BUG | MAJOR | Any code in this language | — |
| [javascript:S6324](rules/javascript/S6324.md) | Regular expressions should not contain control characters | BUG | MAJOR | Any code in this language | — |
| [javascript:S6325](rules/javascript/S6325.md) | Regular expression literals should be used when possible | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6326](rules/javascript/S6326.md) | Regular expressions should not contain multiple spaces | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6327](rules/javascript/S6327.md) | Using unencrypted SNS topics is security-sensitive | SECURITY_HOTSPOT | MAJOR | AWS CDK code only | — |
| [javascript:S6328](rules/javascript/S6328.md) | Replacement strings should reference existing regular expression groups | BUG | MAJOR | Any code in this language | — |
| [javascript:S6329](rules/javascript/S6329.md) | Allowing public network access to cloud resources is security-sensitive | SECURITY_HOTSPOT | BLOCKER | Any code in this language | — |
| [javascript:S6330](rules/javascript/S6330.md) | Using unencrypted SQS queues is security-sensitive | SECURITY_HOTSPOT | MAJOR | AWS CDK code only | — |
| [javascript:S6331](rules/javascript/S6331.md) | Regular expressions should not contain empty groups | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6332](rules/javascript/S6332.md) | Using unencrypted EFS file systems is security-sensitive | SECURITY_HOTSPOT | MAJOR | AWS CDK code only | — |
| [javascript:S6333](rules/javascript/S6333.md) | Creating public APIs is security-sensitive | SECURITY_HOTSPOT | BLOCKER | Any code in this language | — |
| [javascript:S6351](rules/javascript/S6351.md) | Regular expressions with the global flag should be used with caution | BUG | MAJOR | Any code in this language | — |
| [javascript:S6353](rules/javascript/S6353.md) | Regular expression quantifiers and character classes should be used concisely | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6397](rules/javascript/S6397.md) | Character classes in regular expressions should not contain only one character | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6418](rules/javascript/S6418.md) | Hard-coded secrets are security-sensitive | SECURITY_HOTSPOT | BLOCKER | Any code in this language | — |
| [javascript:S6426](rules/javascript/S6426.md) | Exclusive tests should not be commited to version control | BUG | MAJOR | Any code in this language | — |
| [javascript:S6435](rules/javascript/S6435.md) | React "render" functions should return a value | BUG | MAJOR | React code only | — |
| [javascript:S6438](rules/javascript/S6438.md) | Comments inside JSX expressions should be enclosed in curly braces | BUG | MAJOR | React code only | — |
| [javascript:S6439](rules/javascript/S6439.md) | React components should not render non-boolean condition values | BUG | MAJOR | React code only | — |
| [javascript:S6440](rules/javascript/S6440.md) | React Hooks should be properly called | BUG | MAJOR | React code only | — |
| [javascript:S6441](rules/javascript/S6441.md) | Unused methods of React components should be removed | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6442](rules/javascript/S6442.md) | React's useState hook should not be used directly in the render function or body of a component | BUG | MAJOR | React code only | — |
| [javascript:S6443](rules/javascript/S6443.md) | React state setter function should not be called with its matching state variable | BUG | MAJOR | React code only | — |
| [javascript:S6477](rules/javascript/S6477.md) | JSX list components should have a key property | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6478](rules/javascript/S6478.md) | React components should not be nested | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6479](rules/javascript/S6479.md) | JSX list components should not use array indexes as key | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6481](rules/javascript/S6481.md) | React Context Provider values should have stable identities | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6486](rules/javascript/S6486.md) | JSX list components keys should match up between renders | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6509](rules/javascript/S6509.md) | Extra boolean casts should be removed | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6522](rules/javascript/S6522.md) | Import variables should not be reassigned | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6523](rules/javascript/S6523.md) | Optional chaining should not be used if returning "undefined" throws an error | BUG | MAJOR | Any code in this language | — |
| [javascript:S6534](rules/javascript/S6534.md) | Numbers should not lose precision | BUG | MAJOR | Any code in this language | — |
| [javascript:S6535](rules/javascript/S6535.md) | Unnecessary character escapes should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6544](rules/javascript/S6544.md) | Promises should not be misused | BUG | MAJOR | Any code in this language | — |
| [javascript:S6551](rules/javascript/S6551.md) | Objects and classes converted or coerced to strings should define a "toString()" method | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6557](rules/javascript/S6557.md) | Ends of strings should be checked with "startsWith()" and "endsWith()" | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6582](rules/javascript/S6582.md) | Optional chaining should be preferred | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6594](rules/javascript/S6594.md) | "RegExp.exec()" should be preferred over "String.match()" | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6627](rules/javascript/S6627.md) | Users should not use internal APIs | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6635](rules/javascript/S6635.md) | Constructors should not return values | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6637](rules/javascript/S6637.md) | Unnecessary calls to ".bind()" should not be used | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6638](rules/javascript/S6638.md) | Binary expressions should not always return the same value | BUG | MAJOR | Any code in this language | — |
| [javascript:S6643](rules/javascript/S6643.md) | Prototypes of builtin objects should not be modified | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6644](rules/javascript/S6644.md) | Ternary operator should not be used instead of simpler alternatives | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6645](rules/javascript/S6645.md) | Variables should not be initialized to undefined | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6647](rules/javascript/S6647.md) | Unnecessary constructors should be removed | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6650](rules/javascript/S6650.md) | Renaming import, export, and destructuring assignments should not be to the same name | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6653](rules/javascript/S6653.md) | Use Object.hasOwn static method instead of hasOwnProperty | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6654](rules/javascript/S6654.md) | __proto__ property should not be used | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6657](rules/javascript/S6657.md) | Octal escape sequences should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6660](rules/javascript/S6660.md) | If statements should not be the only statement in else blocks | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6661](rules/javascript/S6661.md) | Object spread syntax should be used instead of "Object.assign" | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6666](rules/javascript/S6666.md) | Spread syntax should be used instead of "apply()" | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6671](rules/javascript/S6671.md) | Literals should not be used for promise rejection | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6676](rules/javascript/S6676.md) | Calls to ".call()" and ".apply()" methods should not be redundant | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6679](rules/javascript/S6679.md) | "Number.isNaN()" should be used to check for "NaN" value | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6746](rules/javascript/S6746.md) | In React "this.state" should not be mutated directly | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6747](rules/javascript/S6747.md) | JSX elements should not use unknown properties and attributes | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6748](rules/javascript/S6748.md) | React "children" should not be passed as prop | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6749](rules/javascript/S6749.md) | Redundant React fragments should be removed | CODE_SMELL | MINOR | React code only | — |
| [javascript:S6750](rules/javascript/S6750.md) | The return value of "ReactDOM.render" should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6754](rules/javascript/S6754.md) | The return value of "useState" should be destructured and named symmetrically | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6756](rules/javascript/S6756.md) | "setState" should use a callback when referencing the previous state | BUG | MAJOR | Any code in this language | — |
| [javascript:S6757](rules/javascript/S6757.md) | "this" should not be used in functional components | BUG | MAJOR | Any code in this language | — |
| [javascript:S6761](rules/javascript/S6761.md) | "children" and "dangerouslySetInnerHTML" should not be used together | BUG | MAJOR | Any code in this language | — |
| [javascript:S6763](rules/javascript/S6763.md) | "shouldComponentUpdate" should not be defined when extending "React.PureComponent" | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6766](rules/javascript/S6766.md) | JSX special characters should be escaped | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6767](rules/javascript/S6767.md) | Unused React typed props should be removed | CODE_SMELL | MINOR | React code only | TypeScript, PropTypes |
| [javascript:S6770](rules/javascript/S6770.md) | User-defined JSX components should use Pascal case | CODE_SMELL | MINOR | React code only | — |
| [javascript:S6772](rules/javascript/S6772.md) | Spacing between inline elements should be explicit | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6774](rules/javascript/S6774.md) | React components should validate prop types | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6775](rules/javascript/S6775.md) | All "defaultProps" should have non-required PropTypes | CODE_SMELL | MINOR | React code only | PropTypes, TypeScript |
| [javascript:S6788](rules/javascript/S6788.md) | React's "findDOMNode" should not be used | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6789](rules/javascript/S6789.md) | React's "isMounted" should not be used | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6790](rules/javascript/S6790.md) | String references should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6791](rules/javascript/S6791.md) | React legacy lifecycle methods should not be used | CODE_SMELL | MAJOR | React code only | — |
| [javascript:S6793](rules/javascript/S6793.md) | ARIA properties in DOM elements should have valid values | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6807](rules/javascript/S6807.md) | DOM elements with ARIA roles should have the required properties | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6811](rules/javascript/S6811.md) | DOM elements with ARIA role should only have supported properties | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6819](rules/javascript/S6819.md) | Prefer tag over ARIA role | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6821](rules/javascript/S6821.md) | DOM elements with ARIA roles should have a valid non-abstract role | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6822](rules/javascript/S6822.md) | No redundant ARIA role | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6823](rules/javascript/S6823.md) | DOM elements with the `aria-activedescendant` property should be accessible via the tab key | CODE_SMELL | MAJOR | Any code in this language | JSX |
| [javascript:S6824](rules/javascript/S6824.md) | No ARIA role or property for unsupported DOM elements | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6825](rules/javascript/S6825.md) | Focusable elements should not have "aria-hidden" attribute | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6827](rules/javascript/S6827.md) | Anchors should contain accessible content | CODE_SMELL | MINOR | Any code in this language | — |
| [javascript:S6836](rules/javascript/S6836.md) | "case" and "default" clauses should not contain lexical declarations | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6840](rules/javascript/S6840.md) | DOM elements should use the "autocomplete" attribute correctly | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6841](rules/javascript/S6841.md) | "tabIndex" values should be 0 or -1 | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6842](rules/javascript/S6842.md) | Non-interactive DOM elements should not have interactive ARIA roles | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6843](rules/javascript/S6843.md) | Interactive DOM elements should not have non-interactive ARIA roles | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6844](rules/javascript/S6844.md) | Anchor tags should not be used as buttons | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6845](rules/javascript/S6845.md) | Non-interactive DOM elements should not have the `tabIndex` property | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6846](rules/javascript/S6846.md) | DOM elements should not use the "accesskey" property | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6847](rules/javascript/S6847.md) | Non-interactive elements shouldn't have event handlers | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6848](rules/javascript/S6848.md) | Non-interactive DOM elements should not have an interactive handler | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6850](rules/javascript/S6850.md) | Heading elements should have accessible content | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6851](rules/javascript/S6851.md) | Images should have a non-redundant alternate description | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6852](rules/javascript/S6852.md) | Elements with an interactive role should support focus | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6853](rules/javascript/S6853.md) | Label elements should have a text label and an associated control | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S6859](rules/javascript/S6859.md) | Imports should not use absolute paths | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S6861](rules/javascript/S6861.md) | Mutable variables should not be exported | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S6957](rules/javascript/S6957.md) | Deprecated React APIs should not be used | CODE_SMELL | MINOR | React code only | — |
| [javascript:S6958](rules/javascript/S6958.md) | Literals should not be used as functions | BUG | CRITICAL | Any code in this language | — |
| [javascript:S6959](rules/javascript/S6959.md) | "Array.reduce()" calls should include an initial value | BUG | MAJOR | Any code in this language | — |
| [javascript:S7059](rules/javascript/S7059.md) | Constructors should not contain asynchronous operations | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S7060](rules/javascript/S7060.md) | Module should not import itself | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S878](rules/javascript/S878.md) | Comma operator should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [javascript:S888](rules/javascript/S888.md) | Equality operators should not be used in "for" loop termination conditions | CODE_SMELL | CRITICAL | Any code in this language | — |
| [javascript:S905](rules/javascript/S905.md) | Non-empty statements should change control flow or have at least one side-effect | BUG | MAJOR | Any code in this language | — |
| [javascript:S930](rules/javascript/S930.md) | Function calls should not pass extra arguments | BUG | CRITICAL | Any code in this language | — |

## php.json

[Original export](exports/php.json) — 178 rules.

| Rule key | Name | Type | Severity | Applies to | Context variants |
| --- | --- | --- | --- | --- | --- |
| [php:S100](rules/php/S100.md) | Function names should comply with a naming convention | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S101](rules/php/S101.md) | Class names should comply with a naming convention | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1045](rules/php/S1045.md) | All "catch" blocks should be able to catch exceptions | BUG | MAJOR | Any code in this language | — |
| [php:S105](rules/php/S105.md) | Tabulation characters should not be used | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1066](rules/php/S1066.md) | Mergeable "if" statements should be combined | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1068](rules/php/S1068.md) | Unused "private" fields should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S107](rules/php/S107.md) | Functions should not have too many parameters | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1075](rules/php/S1075.md) | URIs should not be hardcoded | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S108](rules/php/S108.md) | Nested blocks of code should not be left empty | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S110](rules/php/S110.md) | Inheritance tree of classes should not be too deep | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1109](rules/php/S1109.md) | A close curly brace should be located at the beginning of a line | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1110](rules/php/S1110.md) | Redundant pairs of parentheses should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1116](rules/php/S1116.md) | Empty statements should be removed | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S112](rules/php/S112.md) | Generic exceptions ErrorException, RuntimeException and Exception should not be thrown | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1124](rules/php/S1124.md) | Modifiers should be declared in the correct order | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1125](rules/php/S1125.md) | Boolean literals should not be redundant | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1126](rules/php/S1126.md) | Return of boolean expressions should not be wrapped into an "if-then-else" statement | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S113](rules/php/S113.md) | Files should end with a newline | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1131](rules/php/S1131.md) | Lines should not end with trailing whitespaces | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1134](rules/php/S1134.md) | Track uses of "FIXME" tags | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1135](rules/php/S1135.md) | Track uses of "TODO" tags | CODE_SMELL | INFO | Any code in this language | — |
| [php:S114](rules/php/S114.md) | Interface names should comply with a naming convention | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1142](rules/php/S1142.md) | Functions should not contain too many return statements | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1144](rules/php/S1144.md) | Unused "private" methods should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1145](rules/php/S1145.md) | Useless "if(true) {...}" and "if(false){...}" blocks should be removed | BUG | MAJOR | Any code in this language | — |
| [php:S115](rules/php/S115.md) | Constant names should comply with a naming convention | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S1155](rules/php/S1155.md) | "empty()" should be used to test for emptiness | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S116](rules/php/S116.md) | Field names should comply with a naming convention | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S117](rules/php/S117.md) | Local variable and function parameter names should comply with a naming convention | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1172](rules/php/S1172.md) | Unused function parameters should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1185](rules/php/S1185.md) | Overriding methods should do more than simply call the same method in the super class | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1186](rules/php/S1186.md) | Methods should not be empty | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S1192](rules/php/S1192.md) | String literals should not be duplicated | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S121](rules/php/S121.md) | Control structures should use curly braces | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S1226](rules/php/S1226.md) | Function and method parameters' initial values should not be ignored | BUG | MINOR | Any code in this language | — |
| [php:S125](rules/php/S125.md) | Sections of code should not be commented out | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1264](rules/php/S1264.md) | A "while" loop should be used instead of a "for" loop | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S127](rules/php/S127.md) | "for" loop stop conditions should be invariant | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S128](rules/php/S128.md) | Switch cases should end with an unconditional "break" statement | CODE_SMELL | BLOCKER | Any code in this language | — |
| [php:S1301](rules/php/S1301.md) | "switch" statements should have at least 3 "case" clauses | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S131](rules/php/S131.md) | "switch" statements should have "default" clauses | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S1313](rules/php/S1313.md) | Using hardcoded IP addresses is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [php:S138](rules/php/S138.md) | Functions should not have too many lines of code | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1448](rules/php/S1448.md) | Classes should not have too many methods | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1479](rules/php/S1479.md) | "switch" statements should not have too many "case" clauses | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1481](rules/php/S1481.md) | Unused local variables should be removed | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1488](rules/php/S1488.md) | Local variables should not be declared and then immediately returned or thrown | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1523](rules/php/S1523.md) | Dynamically executing code is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [php:S1599](rules/php/S1599.md) | Variable variables should not be used | CODE_SMELL | BLOCKER | Any code in this language | — |
| [php:S1600](rules/php/S1600.md) | Deprecated predefined variables should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1603](rules/php/S1603.md) | Deprecated constructor declarations should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1605](rules/php/S1605.md) | "__construct" functions should not make PHP 4-style calls to parent constructors | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1607](rules/php/S1607.md) | A reason should be provided when skipping a test | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1656](rules/php/S1656.md) | Variables should not be self-assigned | BUG | MAJOR | Any code in this language | — |
| [php:S1697](rules/php/S1697.md) | Short-circuit logic should be used to prevent null pointer dereferences in conditionals | BUG | MAJOR | Any code in this language | — |
| [php:S1751](rules/php/S1751.md) | Loops with at most one iteration should be refactored | BUG | MAJOR | Any code in this language | — |
| [php:S1757](rules/php/S1757.md) | "&lt;?php" and "&lt;?=" tags should be used | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1763](rules/php/S1763.md) | All code should be reachable | BUG | MAJOR | Any code in this language | — |
| [php:S1764](rules/php/S1764.md) | Identical expressions should not be used on both sides of a binary operator | BUG | MAJOR | Any code in this language | — |
| [php:S1765](rules/php/S1765.md) | The "var" keyword should not be used | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1766](rules/php/S1766.md) | More than one property should not be declared per statement | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1780](rules/php/S1780.md) | Closing tag "?&gt;" should be omitted on files containing only PHP | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1781](rules/php/S1781.md) | PHP keywords and constants "true", "false", "null" should be lower case | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1784](rules/php/S1784.md) | Method visibility should be explicitly declared | BUG | MINOR | Any code in this language | — |
| [php:S1788](rules/php/S1788.md) | Method arguments with default values should be last | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1793](rules/php/S1793.md) | "elseif" keyword should be used in place of "else if" keywords | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1848](rules/php/S1848.md) | Objects should not be created to be dropped immediately without being used | BUG | MAJOR | Any code in this language | — |
| [php:S1854](rules/php/S1854.md) | Unused assignments should be removed | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1862](rules/php/S1862.md) | Related "if/else if" statements and "cases" in a "switch" should not have the same condition | BUG | MAJOR | Any code in this language | — |
| [php:S1871](rules/php/S1871.md) | Two branches in a conditional structure should not have exactly the same implementation | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S1940](rules/php/S1940.md) | Boolean checks should not be inverted | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S1998](rules/php/S1998.md) | References should not be passed to function calls | CODE_SMELL | CRITICAL | Any code in this language | Core PHP |
| [php:S2003](rules/php/S2003.md) | "require_once" and "include_once" should be used instead of "require" and "include" | BUG | MINOR | Any code in this language | — |
| [php:S2004](rules/php/S2004.md) | Functions should not be nested too deeply | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S2010](rules/php/S2010.md) | "&amp;&amp;" and "\|\|" should be used | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S2014](rules/php/S2014.md) | "$this" should not be used in a static context | BUG | BLOCKER | Any code in this language | — |
| [php:S2053](rules/php/S2053.md) | Password hashing functions should use an unpredictable salt | VULNERABILITY | CRITICAL | Any code in this language | Core PHP |
| [php:S2068](rules/php/S2068.md) | Hard-coded credentials are security-sensitive | SECURITY_HOTSPOT | BLOCKER | Any code in this language | — |
| [php:S2077](rules/php/S2077.md) | Formatting SQL queries is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [php:S2092](rules/php/S2092.md) | Creating cookies without the "secure" flag is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [php:S2115](rules/php/S2115.md) | A secure password should be used when connecting to a database | VULNERABILITY | BLOCKER | Any code in this language | Core PHP |
| [php:S2123](rules/php/S2123.md) | Values should not be uselessly incremented | BUG | MAJOR | Any code in this language | — |
| [php:S2166](rules/php/S2166.md) | Classes named like "Exception" should extend "Exception" or a subclass | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S2187](rules/php/S2187.md) | TestCases should contain tests | CODE_SMELL | BLOCKER | Any code in this language | — |
| [php:S2201](rules/php/S2201.md) | Return values from functions without side effects should not be ignored | BUG | MAJOR | Any code in this language | — |
| [php:S2234](rules/php/S2234.md) | Parameters should be passed in the correct order | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S2245](rules/php/S2245.md) | Using pseudorandom number generators (PRNGs) is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [php:S2251](rules/php/S2251.md) | A "for" loop update clause should move the counter in the right direction | BUG | MAJOR | Any code in this language | — |
| [php:S2612](rules/php/S2612.md) | Setting loose POSIX file permissions is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [php:S2681](rules/php/S2681.md) | Multiline blocks should be enclosed in curly braces | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S2699](rules/php/S2699.md) | Tests should include assertions | CODE_SMELL | BLOCKER | Any code in this language | — |
| [php:S2737](rules/php/S2737.md) | "catch" clauses should do more than rethrow | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S2755](rules/php/S2755.md) | XML parsers should not be vulnerable to XXE attacks | VULNERABILITY | BLOCKER | Any code in this language | Core PHP |
| [php:S2757](rules/php/S2757.md) | Non-existent operators like "=+" should not be used | BUG | MAJOR | Any code in this language | — |
| [php:S2761](rules/php/S2761.md) | Unary prefix operators should not be repeated | BUG | MAJOR | Any code in this language | — |
| [php:S3011](rules/php/S3011.md) | Reflection should not be used to increase accessibility of classes, methods, or fields | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S3330](rules/php/S3330.md) | Creating cookies without the "HttpOnly" flag is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [php:S3358](rules/php/S3358.md) | Ternary operators should not be nested | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S3360](rules/php/S3360.md) | Test class names should end with "Test" | CODE_SMELL | BLOCKER | Any code in this language | — |
| [php:S3415](rules/php/S3415.md) | Assertion arguments should be passed in the correct order | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S3626](rules/php/S3626.md) | Jump statements should not be redundant | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S3699](rules/php/S3699.md) | The output of functions that don't return anything should not be used | BUG | MAJOR | Any code in this language | — |
| [php:S3776](rules/php/S3776.md) | Cognitive Complexity of functions should not be too high | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S3801](rules/php/S3801.md) | Functions should use "return" consistently | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S3923](rules/php/S3923.md) | All branches in a conditional structure should not have exactly the same implementation | BUG | MAJOR | Any code in this language | — |
| [php:S3972](rules/php/S3972.md) | Conditionals should start on new lines | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S3973](rules/php/S3973.md) | A conditionally executed single line should be denoted by indentation | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S3981](rules/php/S3981.md) | Array or Countable object count comparisons should make sense | BUG | MAJOR | Any code in this language | — |
| [php:S3984](rules/php/S3984.md) | Exceptions should not be created without being thrown | BUG | MAJOR | Any code in this language | — |
| [php:S4143](rules/php/S4143.md) | Array values should not be replaced unconditionally | BUG | MAJOR | Any code in this language | — |
| [php:S4144](rules/php/S4144.md) | Methods should not have identical implementations | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S4423](rules/php/S4423.md) | Weak SSL/TLS protocols should not be used | VULNERABILITY | CRITICAL | Any code in this language | Core PHP |
| [php:S4426](rules/php/S4426.md) | Cryptographic keys should be robust | VULNERABILITY | CRITICAL | Any code in this language | Core PHP |
| [php:S4433](rules/php/S4433.md) | LDAP connections should be authenticated | VULNERABILITY | CRITICAL | Any code in this language | — |
| [php:S4502](rules/php/S4502.md) | Disabling CSRF protections is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [php:S4507](rules/php/S4507.md) | Delivering code in production with debug features activated is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [php:S4524](rules/php/S4524.md) | "default" clauses should be first or last | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S4790](rules/php/S4790.md) | Using weak hashing algorithms is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [php:S4824](rules/php/S4824.md) | References used in "foreach" loops should be "unset" | BUG | CRITICAL | Any code in this language | Core PHP |
| [php:S4828](rules/php/S4828.md) | Signaling processes is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [php:S4830](rules/php/S4830.md) | Server certificates should be verified during SSL/TLS connections | VULNERABILITY | CRITICAL | Any code in this language | cURL |
| [php:S4833](rules/php/S4833.md) | Use of namespaces should be preferred to "include" or "require" functions | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S5042](rules/php/S5042.md) | Expanding archive files without controlling resource consumption is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [php:S5122](rules/php/S5122.md) | Having a permissive Cross-Origin Resource Sharing policy is security-sensitive | SECURITY_HOTSPOT | MINOR | Any code in this language | — |
| [php:S5328](rules/php/S5328.md) | Manual generation of session ID is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [php:S5332](rules/php/S5332.md) | Using clear-text protocols is security-sensitive | SECURITY_HOTSPOT | CRITICAL | Any code in this language | — |
| [php:S5361](rules/php/S5361.md) | `str_replace` should be preferred to `preg_replace` | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S5527](rules/php/S5527.md) | Server hostnames should be verified during SSL/TLS connections | VULNERABILITY | CRITICAL | Any code in this language | cURL |
| [php:S5542](rules/php/S5542.md) | Encryption algorithms should be used with secure mode and padding scheme | VULNERABILITY | CRITICAL | Any code in this language | OpenSSL, Mcrypt |
| [php:S5547](rules/php/S5547.md) | Cipher algorithms should be robust | VULNERABILITY | CRITICAL | Any code in this language | Mcrypt, OpenSSL |
| [php:S5632](rules/php/S5632.md) | Raised Exceptions must derive from Throwable | BUG | BLOCKER | Any code in this language | — |
| [php:S5693](rules/php/S5693.md) | Allowing requests with excessive content length is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [php:S5708](rules/php/S5708.md) | Caught Exceptions must derive from Throwable | BUG | BLOCKER | Any code in this language | — |
| [php:S5713](rules/php/S5713.md) | A subclass should not be in the same "catch" clause as a parent class | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S5779](rules/php/S5779.md) | Assertion failure exceptions should not be ignored | BUG | CRITICAL | Any code in this language | — |
| [php:S5785](rules/php/S5785.md) | PHPUnit assertTrue/assertFalse should be simplified to the corresponding dedicated assertion | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S5797](rules/php/S5797.md) | Constants should not be used as conditions | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S5808](rules/php/S5808.md) | Authorizations should be based on strong decisions | VULNERABILITY | MAJOR | Any code in this language | Symfony, Laravel |
| [php:S5842](rules/php/S5842.md) | Repeated patterns in regular expressions should not match the empty string | BUG | MINOR | Any code in this language | — |
| [php:S5843](rules/php/S5843.md) | Regular expressions should not be too complicated | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S5850](rules/php/S5850.md) | Alternatives in regular expressions should be grouped when used with anchors | BUG | MAJOR | Any code in this language | — |
| [php:S5855](rules/php/S5855.md) | Regex alternatives should not be redundant | BUG | MAJOR | Any code in this language | — |
| [php:S5857](rules/php/S5857.md) | Character classes should be preferred over reluctant quantifiers in regular expressions | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S5863](rules/php/S5863.md) | Assertions should not compare an object to itself | BUG | MAJOR | Any code in this language | — |
| [php:S5868](rules/php/S5868.md) | Unicode Grapheme Clusters should be avoided inside regex character classes | BUG | MAJOR | Any code in this language | — |
| [php:S5869](rules/php/S5869.md) | Character classes in regular expressions should not contain the same character twice | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S5876](rules/php/S5876.md) | A new session should be created during user authentication | VULNERABILITY | CRITICAL | Any code in this language | — |
| [php:S5911](rules/php/S5911.md) | Class of caught exception should be defined | BUG | BLOCKER | Any code in this language | Core PHP |
| [php:S5994](rules/php/S5994.md) | Regex patterns following a possessive quantifier should not always fail | BUG | CRITICAL | Any code in this language | — |
| [php:S5996](rules/php/S5996.md) | Regex boundaries should not be used in a way that can never be matched | BUG | CRITICAL | Any code in this language | — |
| [php:S6001](rules/php/S6001.md) | Back references in regular expressions should only refer to capturing groups that are matched before the reference | BUG | CRITICAL | Any code in this language | — |
| [php:S6002](rules/php/S6002.md) | Regex lookahead assertions should not be contradictory | BUG | CRITICAL | Any code in this language | — |
| [php:S6019](rules/php/S6019.md) | Reluctant quantifiers in regular expressions should be followed by an expression that can't match the empty string | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S6035](rules/php/S6035.md) | Single-character alternations in regular expressions should be replaced with character classes | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S6323](rules/php/S6323.md) | Alternation in regular expressions should not contain empty alternatives | BUG | MAJOR | Any code in this language | — |
| [php:S6326](rules/php/S6326.md) | Regular expressions should not contain multiple spaces | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S6328](rules/php/S6328.md) | Replacement strings should reference existing regular expression groups | BUG | MAJOR | Any code in this language | — |
| [php:S6331](rules/php/S6331.md) | Regular expressions should not contain empty groups | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S6341](rules/php/S6341.md) | WordPress theme and plugin editors are security-sensitive | SECURITY_HOTSPOT | MAJOR | WordPress code only | — |
| [php:S6343](rules/php/S6343.md) | Disabling automatic updates is security-sensitive | SECURITY_HOTSPOT | MAJOR | Any code in this language | — |
| [php:S6344](rules/php/S6344.md) | Constants should not be redefined | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S6345](rules/php/S6345.md) | Allowing all external requests from a WordPress server is security-sensitive | SECURITY_HOTSPOT | MAJOR | WordPress code only | — |
| [php:S6346](rules/php/S6346.md) | Allowing unauthenticated database repair in WordPress is security-sensitive | SECURITY_HOTSPOT | MAJOR | WordPress code only | — |
| [php:S6347](rules/php/S6347.md) | WordPress options should not be defined at the end of "wp-config.php" | CODE_SMELL | MAJOR | WordPress code only | WordPress |
| [php:S6348](rules/php/S6348.md) | Allowing unfiltered HTML content in WordPress is security-sensitive | SECURITY_HOTSPOT | MAJOR | WordPress code only | — |
| [php:S6349](rules/php/S6349.md) | WordPress option names should not be misspelled | CODE_SMELL | MAJOR | WordPress code only | WordPress |
| [php:S6353](rules/php/S6353.md) | Regular expression quantifiers and character classes should be used concisely | CODE_SMELL | MINOR | Any code in this language | — |
| [php:S6393](rules/php/S6393.md) | Regular expressions should have valid delimiters | BUG | CRITICAL | Any code in this language | Core PHP |
| [php:S6395](rules/php/S6395.md) | Non-capturing groups without quantifier should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S6396](rules/php/S6396.md) | Superfluous curly brace quantifiers should be avoided | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S6397](rules/php/S6397.md) | Character classes in regular expressions should not contain only one character | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S6418](rules/php/S6418.md) | Hard-coded secrets are security-sensitive | SECURITY_HOTSPOT | BLOCKER | Any code in this language | — |
| [php:S6437](rules/php/S6437.md) | Credentials should not be hard-coded | VULNERABILITY | BLOCKER | Any code in this language | — |
| [php:S6600](rules/php/S6600.md) | Unnecessary parentheses should not be used for constructs | CODE_SMELL | CRITICAL | Any code in this language | — |
| [php:S836](rules/php/S836.md) | Variables should be initialized before use | BUG | MAJOR | Any code in this language | — |
| [php:S905](rules/php/S905.md) | Non-empty statements should change control flow or have at least one side-effect | BUG | MAJOR | Any code in this language | — |
| [php:S907](rules/php/S907.md) | "goto" statement should not be used | CODE_SMELL | MAJOR | Any code in this language | — |
| [php:S930](rules/php/S930.md) | The number of arguments passed to a function should match the number of parameters | BUG | MAJOR | Any code in this language | — |
