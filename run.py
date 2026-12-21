import sys, os
import subprocess

# Same workflow as the lab's run.py:
#   python run.py gen    -> regenerate the ANTLR parser (Tuấn Tú only, needs Java)
#   python run.py test   -> run all pytest tests
#   python run.py ast <file.qz>  -> print the AST string of a .qz file

DIR = os.path.dirname(os.path.abspath(__file__))
ANTLR_JAR = os.environ.get('ANTLR_JAR', 'C:/antlr/antlr4-4.9.2-complete.jar')  # your location is going here
CPL_Dest = 'quizscript/generated'   # relative to DIR, so generated headers carry no machine path
SRC = 'grammar/QuizScript.g4'


def printUsage():
    print('python run.py gen')
    print('python run.py test')
    print('python run.py ast <file.qz>')


def printBreak():
    print('-----------------------------------------------')


def generateAntlr2Python():
    print('Antlr4 is running...', flush=True)
    # -Xexact-output-dir: put files directly in generated/ (not generated/grammar/)
    result = subprocess.run(['java', '-jar', ANTLR_JAR, '-o', CPL_Dest, '-Xexact-output-dir',
                             '-no-listener', '-visitor', '-Dlanguage=Python3', SRC], cwd=DIR)
    print('Generate successfully' if result.returncode == 0 else 'Generate FAILED')
    return result.returncode


def runTest():
    print('Running testcases...', flush=True)
    return subprocess.run([sys.executable, '-m', 'pytest', '-v'], cwd=DIR).returncode


def printAst(filename):
    from quizscript.parser import parse
    with open(filename, encoding='utf-8-sig') as f:
        print('This is ast string: ', parse(f.read()))
    return 0


def main(argv):
    # Windows consoles default to cp1252; force UTF-8 so Vietnamese text prints correctly
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    print('Complete jar file ANTLR  :  ' + str(ANTLR_JAR))
    print('Length of arguments      :  ' + str(len(argv)))
    printBreak()
    sys.stdout.flush()

    if len(argv) < 1:
        printUsage()
    elif argv[0] == 'gen':
        return generateAntlr2Python()
    elif argv[0] == 'test':
        return runTest()
    elif argv[0] == 'ast' and len(argv) == 2:
        return printAst(argv[1])
    else:
        printUsage()
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
