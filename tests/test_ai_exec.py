"""Kiểm tra khóa học AI for Executives (ai-exec): danh mục khóa, phân lập lớp học,
tệp mẫu độc lập tải được, đáp án giảng viên khớp schema & board, ẩn/hiện gợi ý,
4 chế độ ExecLab AI-centric và không còn cốt truyện dự án đơn lẻ cũ.
"""
import os
import re
import tempfile
import unittest
from pathlib import Path


class AiExecCourse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        os.environ['SQLITE_PATH'] = str(Path(cls.temp.name) / 'test.db')
        os.environ['TEACHER_PASSWORD'] = 'test-teacher-only'
        os.environ.pop('DATABASE_URL', None)
        from fastapi.testclient import TestClient
        from app.main import app
        cls.client = TestClient(app)
        cls.client.__enter__()
        cls.headers = {'X-Requested-With': 'fetch'}
        cls.client.post('/api/t/login', json={'password': 'test-teacher-only'}, headers=cls.headers).raise_for_status()

    @classmethod
    def tearDownClass(cls):
        cls.client.__exit__(None, None, None)
        from app import db
        db.engine.dispose()
        cls.temp.cleanup()

    def post(self, url, data):
        return self.client.post(url, json=data, headers=self.headers)

    def test_course_registered_with_7_modules(self):
        courses = {c['id']: c for c in self.client.get('/api/courses').json()}
        self.assertIn('ai-exec', courses)
        self.assertEqual([m['no'] for m in courses['ai-exec']['modules']], [0, 1, 2, 3, 4, 5, 6])
        self.assertIn('AI for Executives', courses['ai-exec']['title'])
        self.assertIn('AI', courses['ai-exec']['title'])

    def test_exec_class_lifecycle_and_isolation(self):
        room = self.post('/api/t/classes', {'name': 'AI Giám đốc – Khóa 01', 'course': 'ai-exec'}).json()
        cid = room['id']
        self.assertEqual(room['course'], 'ai-exec')

        st = self.post('/api/join', {'code': room['code'], 'name': 'Giám đốc Minh'}).json()
        auth = {'Authorization': 'Bearer ' + st['token']}

        state = self.client.get('/api/s/state', headers=auth).json()
        self.assertEqual(state['cls']['course'], 'ai-exec')
        # Khóa ai-exec mở sẵn toàn bộ 6 buổi, toàn bộ nội dung và toàn bộ bài tập/trắc nghiệm ngay khi tạo lớp
        self.assertEqual([m['no'] for m in state['modules']], [0, 1, 2, 3, 4, 5, 6])
        self.assertTrue(state['activities'])
        self.assertTrue(all(a['status'] == 'open' for a in state['activities']))
        for no in range(1, 7):
            mod = self.client.get(f'/api/s/module/{no}', headers=auth).json()
            self.assertEqual(mod['sections'][0]['id'], 's0')
            self.assertGreaterEqual(len(mod['sections']), 4)

        # Buổi 7+ và hoạt động khóa khác bị từ chối
        self.assertEqual(self.client.patch(f'/api/t/classes/{cid}', json={'active_module': 7}, headers=self.headers).status_code, 400)
        self.assertEqual(self.post(f'/api/t/classes/{cid}/activities/ai01-th1', {'status': 'open'}).status_code, 404)
        self.assertEqual(self.post(f'/api/t/classes/{cid}/activities/m01-th1', {'status': 'open'}).status_code, 404)

        # Học viên làm ngay bài Buổi 2 (đã mở sẵn), và gợi ý đáp án chỉ hiện khi giảng viên công bố
        act = self.client.get('/api/s/activity/ex02-th2', headers=auth).json()
        self.assertEqual(act['fields'][0]['type'], 'board')
        self.assertEqual(act['fields'][1]['type'], 'table')
        r = self.client.post(
            '/api/s/activity/ex02-th2',
            json={'payload': {'fields': {'nguyen_tac_kiem_soat': 'AI bóc tách, Excel kiểm số học, người mở đúng trang gốc để duyệt'}}},
            headers=auth,
        )
        self.assertEqual(r.status_code, 200)

        def has_reveal():
            secs = self.client.get('/api/s/module/2', headers=auth).json()['sections']
            return any(b.get('reveal') for s in secs for b in s['blocks'])

        self.assertFalse(has_reveal())
        self.post(f'/api/t/classes/{cid}/activities/ex02-th2', {'status': 'revealed'}).raise_for_status()
        self.assertTrue(has_reveal())

        # Trắc nghiệm tự chấm Buổi 2 (đã mở sẵn, đáp án đúng: B, B, B, A)
        r = self.client.post(
            '/api/s/activity/ex02-check',
            headers=auth,
            json={'payload': {'answers': {'q1': 'B', 'q2': 'B', 'q3': 'B', 'q4': 'A'}}},
        ).json()
        self.assertEqual(r['response']['version'], 1)
        res = self.client.get(f'/api/t/classes/{cid}/activities/ex02-check/results').json()
        self.assertEqual((res['responses'][0]['score'], res['responses'][0]['max_score']), (4, 4))

        # Kiểm tra bài thi cuối khóa Buổi 6: 18 câu chia đều 3 câu cho mỗi buổi 1..6
        m6 = self.client.get('/api/t/module/6?course=ai-exec').json()
        exam = next(a for a in m6['activities'] if a['id'] == 'ex06-exam')
        self.assertEqual(len(exam['questions']), 18)
        for no in range(1, 7):
            self.assertEqual(sum(1 for q in exam['questions'] if q.get('module') == no), 3, no)

    def test_practice_boards_answer_keys_and_files(self):
        from app.content import ACTIVITIES, course_modules
        mods = course_modules('ai-exec')

        # Mọi bài thực hành ex01-th1 .. ex06-th6 đều có bảng kéo-thả và đáp án giảng viên khớp hoàn toàn
        for no in range(1, 7):
            aid = f'ex0{no}-th{no}'
            act = ACTIVITIES[aid]
            ans_resp = self.client.get(f'/api/t/answers/{aid}')
            self.assertEqual(ans_resp.status_code, 200, aid)
            ans_fields = ans_resp.json()['fields']
            self.assertEqual(set(ans_fields), {f['key'] for f in act['fields']}, aid)

            board_field = next(f for f in act['fields'] if f['type'] == 'board')
            ans_board = ans_fields[board_field['key']]
            self.assertEqual({n['id'] for n in ans_board['nodes']}, {n['id'] for n in board_field['nodes']}, aid)

        # Mọi link file tải về trong tất cả 7 module đều trả 200 OK (11 tệp mẫu độc lập)
        raw = str(mods)
        links = set(re.findall(r'/static/labs/exec/[^"\'<> ]+', raw))
        self.assertEqual(len(links), 11)
        for url in links:
            self.assertEqual(self.client.get(url).status_code, 200, url)

        # Khóa mới tập trung vào AI, không còn cốt truyện dự án đơn lẻ cũ
        for legacy in ('An Phát Office', 'Minh Quân', 'Hưng Thịnh', 'C-501', 'AP-CS-2026-01'):
            self.assertNotIn(legacy, raw, legacy)

        # Đảm bảo 6 mảng năng lực AI & các trụ cột lý thuyết AI chuyên sâu đều có mặt
        for pillar in ('Multimodal', 'Deep Research', 'Python Sandbox', 'RAG', 'MCP', 'Vibe Coding', 'Claude Code',
                       'Self-Attention', 'Test-time Compute', 'Sycophancy', 'Diffusion', 'Hybrid Search', 'Shadow AI', 'ReAct', 'AI Maturity Model'):
            self.assertIn(pillar, raw, pillar)

        # Kiểm tra 4 chế độ ExecLab widget mới được gắn đủ trong giáo trình và execlab.js được nạp trên cả 2 trang
        modes = {
            b['spec']['mode']
            for m in mods.values()
            for s in m['sections']
            for b in s['blocks']
            if b.get('t') == 'widget' and b.get('name') == 'execlab'
        }
        self.assertEqual(modes, {'modelpicker', 'datademo', 'simulator', 'miniapp'})
        self.assertEqual(self.client.get('/static/execlab.js').status_code, 200)
        for page in ('learn.html', 'teacher.html'):
            self.assertIn('/static/execlab.js', Path(f'app/static/{page}').read_text(encoding='utf-8'))
        self.assertIn('ai-exec', Path('app/static/index.html').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
