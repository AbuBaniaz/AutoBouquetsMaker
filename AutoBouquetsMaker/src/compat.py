# Use six where the image has it, otherwise provide the parts ABM needs (Python 3 only).
try:
	import six
	from six.moves.urllib.request import Request, urlopen  # noqa: F401
	from six.moves.urllib.parse import quote  # noqa: F401
except ImportError:
	from io import StringIO as _StringIO
	from urllib.request import Request, urlopen  # noqa: F401
	from urllib.parse import quote  # noqa: F401

	class six:
		PY2 = False
		PY3 = True
		StringIO = _StringIO
		unichr = chr

		@staticmethod
		def ensure_str(s, encoding='utf-8', errors='strict'):
			if isinstance(s, bytes):
				return s.decode(encoding, errors)
			if isinstance(s, str):
				return s
			raise TypeError("not expecting type '%s'" % type(s))

		ensure_text = ensure_str

		@staticmethod
		def ensure_binary(s, encoding='utf-8', errors='strict'):
			if isinstance(s, str):
				return s.encode(encoding, errors)
			if isinstance(s, bytes):
				return s
			raise TypeError("not expecting type '%s'" % type(s))
