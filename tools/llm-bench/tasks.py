# 12 small coding tasks written for this benchmark (not taken from public sets), each with unit tests.
TASKS = [
 ("parse_duration", "def parse_duration(s: str) -> int",
  "Convert a duration like '1h30m15s', '45m', '2h' or '90s' into total seconds. Units h, m, s appear at most once each, in that order. Raise ValueError for empty or malformed input such as '', '1x', 'h', '1h1h' or '30s1m'.",
  """assert parse_duration('1h30m15s')==5415
assert parse_duration('45m')==2700
assert parse_duration('2h')==7200
assert parse_duration('90s')==90
for bad in ['','1x','h','1h1h','30s1m']:
    try:
        parse_duration(bad)
    except ValueError:
        continue
    raise SystemExit('no error for '+repr(bad))"""),
 ("merge_intervals", "def merge_intervals(intervals: list[list[int]]) -> list[list[int]]",
  "Merge overlapping or touching closed intervals and return them sorted by start. [[1,3],[3,5]] merges to [[1,5]]. Do not modify the input list or its inner lists.",
  """a=[[8,10],[1,3],[2,6],[15,18]]
assert merge_intervals(a)==[[1,6],[8,10],[15,18]]
assert a==[[8,10],[1,3],[2,6],[15,18]]
assert merge_intervals([[1,3],[3,5]])==[[1,5]]
assert merge_intervals([])==[]
assert merge_intervals([[5,7],[1,10]])==[[1,10]]"""),
 ("int_to_roman", "def int_to_roman(n: int) -> str",
  "Convert an integer from 1 to 3999 to a Roman numeral using subtractive notation. Raise ValueError outside that range.",
  """assert int_to_roman(1994)=='MCMXCIV'
assert int_to_roman(4)=='IV'
assert int_to_roman(3999)=='MMMCMXCIX'
assert int_to_roman(58)=='LVIII'
for bad in [0,4000,-1]:
    try:
        int_to_roman(bad)
    except ValueError:
        continue
    raise SystemExit('no error')"""),
 ("LRUCache", "class LRUCache with __init__(self, capacity: int), get(self, key) and put(self, key, value)",
  "Implement a least-recently-used cache. get returns the value, or -1 for a missing key. Both get and put mark a key as most recently used. When put adds a key beyond capacity, evict the least recently used key.",
  """c=LRUCache(2)
c.put(1,1); c.put(2,2)
assert c.get(1)==1
c.put(3,3)
assert c.get(2)==-1
c.put(4,4)
assert c.get(1)==-1
assert c.get(3)==3 and c.get(4)==4
c.put(3,30)
c.put(5,5)
assert c.get(4)==-1 and c.get(3)==30"""),
 ("slugify", "def slugify(title: str) -> str",
  "Make a URL slug: lowercase, replace accented Latin letters with their ASCII base letter (é to e, ü to u), treat every other non-alphanumeric character as a separator, join the words with single hyphens, no leading or trailing hyphens.",
  """assert slugify('Hello, World!')=='hello-world'
assert slugify('  Crème Brûlée -- Recipe  ')=='creme-brulee-recipe'
assert slugify('Über 9000%')=='uber-9000'
assert slugify('---')==''
assert slugify('C++ & Rust_lang')=='c-rust-lang'"""),
 ("parse_csv_line", "def parse_csv_line(line: str) -> list[str]",
  "Split one CSV line on commas without using the csv module. Fields may be wrapped in double quotes; inside quotes commas are literal and a doubled quote (two double-quote characters) means one quote character. Empty fields are kept.",
  '''assert parse_csv_line('a,b,c')==['a','b','c']
assert parse_csv_line('"a,b",c')==['a,b','c']
assert parse_csv_line('x,"say ""hi""",y')==['x','say "hi"','y']
assert parse_csv_line('a,,c,')==['a','','c','']'''),
 ("top_k_words", "def top_k_words(text: str, k: int) -> list[str]",
  "Return the k most frequent words, case-insensitive, where a word is a run of letters and apostrophes with apostrophes stripped from both ends. Break ties alphabetically. Return fewer than k if there are fewer distinct words.",
  """assert top_k_words("The cat and THE hat. the CAT's 'and' it.",2)==['the','and']
assert top_k_words('b a c a b a',2)==['a','b']
assert top_k_words('one',5)==['one']
assert top_k_words('x y z',2)==['x','y']"""),
 ("valid_ipv4", "def valid_ipv4(s: str) -> bool",
  "Return True only for dotted-quad IPv4 addresses: exactly four decimal parts from 0 to 255, no leading zeros (a single 0 is fine), no spaces or signs.",
  """assert valid_ipv4('192.168.1.1') and valid_ipv4('0.0.0.0') and valid_ipv4('255.255.255.255')
for b in ['256.1.1.1','1.2.3','01.2.3.4','1.2.3.4.5','1.2.3.-4',' 1.2.3.4','1.2.3.4 ','a.b.c.d','1..3.4','','1.2.3.+4']:
    assert not valid_ipv4(b), b"""),
 ("flatten", "def flatten(items) -> list",
  "Flatten arbitrarily nested lists and tuples into one flat list, keeping order. Strings, bytes and dicts are leaf values and must not be split.",
  """assert flatten([1,[2,[3,(4,5)]],6])==[1,2,3,4,5,6]
assert flatten(['ab',['cd',[b'x']]])==['ab','cd',b'x']
assert flatten([])==[]
assert flatten([[],[[]],{'a':1}])==[{'a':1}]"""),
 ("diff_dicts", "def diff_dicts(old: dict, new: dict) -> dict",
  "Return {'added': {...}, 'removed': {...}, 'changed': {key: (old_value, new_value)}} comparing two flat dicts. Keys whose values are equal appear nowhere.",
  """r=diff_dicts({'a':1,'b':2,'c':3},{'a':1,'b':20,'d':4})
assert r=={'added':{'d':4},'removed':{'c':3},'changed':{'b':(2,20)}}
assert diff_dicts({},{})=={'added':{},'removed':{},'changed':{}}"""),
 ("semver_compare", "def semver_compare(a: str, b: str) -> int",
  "Compare two semantic versions MAJOR.MINOR.PATCH with an optional -prerelease part. Prerelease identifiers are dot-separated; numeric ones compare numerically and rank lower than alphanumeric ones, which compare as strings; a shorter set of identifiers ranks lower when all earlier ones are equal. A version with a prerelease ranks lower than the same version without one. Return -1, 0 or 1.",
  """assert semver_compare('1.2.3','1.10.0')==-1
assert semver_compare('2.0.0','2.0.0')==0
assert semver_compare('1.0.0-alpha','1.0.0')==-1
assert semver_compare('1.0.0-alpha.1','1.0.0-alpha.beta')==-1
assert semver_compare('1.0.0-beta.11','1.0.0-beta.2')==1
assert semver_compare('1.0.0-rc.1','1.0.0-beta.11')==1
assert semver_compare('1.0.0-alpha','1.0.0-alpha.1')==-1"""),
 ("binary_search", "def binary_search(arr: list[int], x: int) -> int",
  """This version has bugs. Return a corrected function that returns the index of x in the sorted list arr, or -1, and never loops forever.

def binary_search(arr, x):
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < x:
            lo = mid
        elif arr[mid] > x:
            hi = mid - 1
        else:
            return mid
    return -1""",
  """a=[1,3,5,7,9,11]
for i,v in enumerate(a): assert binary_search(a,v)==i
for v in [0,2,4,12]: assert binary_search(a,v)==-1
assert binary_search([],3)==-1
assert binary_search([5],5)==0"""),
]

def prompt(t):
    name, sig, spec, _ = t
    return (f"Write Python 3 code for: {sig}\n\n{spec}\n\nUse only the standard library. "
            "Reply with exactly one ```python code block containing the complete implementation and nothing else.")
