# -*- coding: utf-8 -*-
"""Helper utility function for customization."""
import sys
import os
import docutils
import subprocess

READTHEDOCS_BUILD = (os.environ.get('READTHEDOCS', None) is not None)

if not os.path.exists('web-data'):
  subprocess.call(['git', 'clone', 'https://github.com/dmlc/web-data'])
else:
  subprocess.call(['git', 'pull'], cwd='web-data')

sys.stderr.write('READTHEDOCS=%s\n' % (READTHEDOCS_BUILD))
