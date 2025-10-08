import json
import os
import sys
import datetime

try:
    from opencc import OpenCC
except Exception:
    print("[ERROR] OpenCC 未安裝。請先執行: python -m pip install opencc-python-reimplemented", file=sys.stderr)
    sys.exit(1)


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    games_json = os.path.join(root, 'games.json')

    if not os.path.isfile(games_json):
        print(f"[ERROR] 找不到 games.json: {games_json}", file=sys.stderr)
        sys.exit(2)

    with open(games_json, 'r', encoding='utf8') as f:
        try:
            data = json.load(f)
        except Exception as e:
            print(f"[ERROR] 讀取 JSON 失敗: {e}", file=sys.stderr)
            sys.exit(3)

    cc = OpenCC('s2twp')  # 簡體到繁體（臺灣用語）

    games = data.get('games', {})
    total = len(games)
    updated = 0
    missing = 0

    for identifier, info in games.items():
        name = info.get('name', {})
        zh_hans = name.get('zh-Hans', '')
        zh_hant = name.get('zh-Hant')

        need_update = False
        if not zh_hant or not str(zh_hant).strip():
            need_update = True
            missing += 1
        elif zh_hant == zh_hans and zh_hans:
            need_update = True

        if need_update:
            converted = cc.convert(zh_hans) if zh_hans else ''
            name['zh-Hant'] = converted
            info['name'] = name
            updated += 1

    ts = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    backup_path = games_json + f'.bak-{ts}'
    try:
        with open(backup_path, 'w', encoding='utf8') as fb:
            json.dump(data, fb, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[WARN] 建立備份失敗: {e}", file=sys.stderr)

    try:
        with open(games_json, 'w', encoding='utf8') as fw:
            json.dump(data, fw, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[ERROR] 寫回 games.json 失敗: {e}", file=sys.stderr)
        sys.exit(4)

    print(f"完成：共 {total} 筆，更新 {updated} 筆（其中缺少繁體欄位 {missing} 筆）。")
    print(f"備份檔：{backup_path}")


if __name__ == '__main__':
    main()
