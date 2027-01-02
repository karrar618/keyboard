# يرفع نسخة الفحص على فرع test-google: python3 push_test.py [compile|e2e] [apis] [سكربت]
import subprocess,sys,shutil,os,re
mode=sys.argv[1] if len(sys.argv)>1 else 'compile';apis=sys.argv[2] if len(sys.argv)>2 else '34';script=sys.argv[3] if len(sys.argv)>3 else 'e2e.py';ANIM=sys.argv[4] if len(sys.argv)>4 else '31';CASES=sys.argv[5] if len(sys.argv)>5 else 'x'
W='/home/claude/w';R='/home/claude/keyboard'
def sh(c,**k):return subprocess.run(c,shell=True,capture_output=True,text=True,cwd=R,**k)
sh('git fetch -q origin main; git checkout -q -f -B test-google origin/main; git clean -fdq')
for d in ['android','assets','tools']:
    shutil.rmtree(f'{R}/{d}',ignore_errors=True)
    shutil.copytree(f'{W}/{d}',f'{R}/{d}',ignore=shutil.ignore_patterns('key.p12','build','.gradle'))
shutil.rmtree(f'{R}/ai',ignore_errors=True);shutil.copytree(f'{W}/ai',f'{R}/ai')
for f in ['version.json','.gitignore','keyboard.html','home.html','index.html','firebase-rules.json']:
    if os.path.exists(f'{W}/{f}'):shutil.copy(f'{W}/{f}',R)
b=open(f'{W}/.github/workflows/build.yml').read()
b=b[:b.index('      - name: Publish')].replace('name: build\n','name: test\n',1)
b=re.sub(r"on:\n.*?permissions:\n  contents: write","on:\n  push:\n    branches: [test-google]\npermissions:\n  contents: read",b,flags=re.S)
if mode=='e2e':
    b=b.replace('        run: python3 tools/fb.py','        run: FB_EMU=10.0.2.2 python3 tools/fb.py').replace('gradle -p android :app:assembleRelease','gradle -p android :app:assembleRelease -PtestHost=10.0.2.2')
    if script=='up.py':
        b=b.rstrip()+'''
      - name: Newer build
        run: |
          cp android/app/build/outputs/apk/release/app-release.apk /tmp/old.apk
          sed -i "s/const VER='[0-9.]*'/const VER='9.9'/" android/app/src/main/assets/home.html android/app/src/main/assets/keyboard.html
          sleep 61
          gradle -p android :app:assembleRelease -PtestHost=10.0.2.2 -PverName=9.9
          mkdir -p /tmp/up && cp android/app/build/outputs/apk/release/app-release.apk /tmp/up/SwiftType.bin
      - uses: actions/upload-artifact@v4
        with:
          name: newer
          path: /tmp/up
'''
    os.makedirs(f'{R}/t',exist_ok=True)
    for f in os.listdir(f'{W}/t'):
        if os.path.isfile(f'{W}/t/{f}'):shutil.copy(f'{W}/t/{f}',f'{R}/t/')
    b=b.rstrip()+'''
  rules:
    runs-on: ubuntu-latest
    timeout-minutes: 12
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: 21
      - run: |
          npm i -g firebase-tools@14 > /dev/null 2>&1
          cp firebase-rules.json t/rules.json
          (cd t && nohup firebase emulators:start --only auth,database --project swifttype-bd50e > fb.log 2>&1 &) ; sleep 25; tail -8 t/fb.log
          python3 t/rules_t.py || { tail -30 t/fb.log; tail -20 t/database-debug.log; exit 1; }
          python3 t/ai_rules.py
          python3 t/rules_old.py
'''
    if apis!='0':b+=f'''
  phone:
    needs: apk
    runs-on: ubuntu-latest
    timeout-minutes: 40
    strategy:
      fail-fast: false
      matrix:
        api: [{apis}]
        case: [{CASES}]
    env:
      CASE: ${{{{ matrix.case }}}}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/download-artifact@v4
        with:
          name: SwiftType-apk
          path: t
      - uses: actions/download-artifact@v4
        continue-on-error: true
        with:
          name: newer
          path: t/up
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: 21
      - run: |
          ls -la t; mv t/*.apk t/app.apk
          pip install websocket-client pillow
          npm i -g firebase-tools@14 > /dev/null 2>&1
          echo 'KERNEL=="kvm", GROUP="kvm", MODE="0666", OPTIONS+="static_node=kvm"' | sudo tee /etc/udev/rules.d/99-kvm4all.rules
          sudo udevadm control --reload-rules
          sudo udevadm trigger --name-match=kvm
          cp firebase-rules.json t/rules.json
          cd t && (nohup firebase emulators:start --only auth,database --project swifttype-bd50e > fb.log 2>&1 &) ; sleep 30; tail -8 fb.log || true
      - uses: reactivecircus/android-emulator-runner@v2
        with:
          api-level: ${{{{ matrix.api }}}}
          target: google_apis
          arch: x86_64
          profile: pixel_4
          disable-animations: ${{{{ matrix.api > {ANIM} }}}}
          ram-size: 4096M
          cores: 3
          emulator-boot-timeout: 900
          script: python3 t/{script}
'''
open(f'{R}/.github/workflows/build.yml','w').write(b)
print(sh('git add -A && git commit -qm "فحص" && git push -f origin test-google 2>&1 | tail -1').stdout)
import time;time.sleep(7)
print(sh('gh run list --repo karrar618/keyboard --branch test-google --limit 1 | cut -f7').stdout)
