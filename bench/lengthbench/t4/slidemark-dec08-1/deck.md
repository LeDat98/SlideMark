theme: none
lang: ja
colors: bg=#FFFFFF fg=#1E2A32 primary=#14304A secondary=#1F7A74 accent=#C2410C surface=#EEF3F5 border=#CBD5DB muted=#5B6B75
fonts: heading="Meiryo" body="Meiryo" ea="Meiryo"
sizes: title=34 heading=18 body=15 lead=18 table=14 footnote=10
style: radius=6 title.band=none border=border icon.disc=secondary table.header.fill=primary palette=primary,secondary,#8FB8B5,#B9C4CB,accent
footer: 北斗クラウド株式会社 取締役会資料
num: on

# 北斗クラウド 中期経営計画 2027–2029
@cover bg=primary dark
## 北斗クラウド株式会社 取締役会資料 2027年4月

# 社長メッセージ
@stairs dir=up
## 成長
- 3年で売上を2倍、営業利益率を20%へ
## 顧客価値
- 顧客の業務時間を年間1,000万時間削減する
## 方針 {.focal}
- 「現場が使い続けるSaaS」をつくる

# 市場環境
> 中小企業向けSaaS市場は3年で約1.75倍に拡大
@2x2
## 市場規模 {icon=chart .focal}
- 国内の中小企業向けSaaS市場は2026年の1.2兆円から2029年に2.1兆円へ
## 会計の導入 {icon=yen}
- クラウド会計の導入率は中小企業で38%
## 人手不足 {icon=user}
- 人手不足を理由にITを導入した企業は前年比+22%
## 競合 {icon=flag}
- 競合上位3社のシェア合計は41%

# 2029年度の数値目標
@kpi defaults
## 売上高 {.kpi .hero}
420億円
（2026年度 210億円）
## 営業利益率 {.kpi}
20%
（同 11%）
## ARR {.kpi}
380億円
## 解約率 {.kpi}
年0.8%以下
（同 1.4%）
## 有料顧客数 {.kpi}
48,000社
（同 26,000社）

# 顧客セグメント別の売上構成（2026年度）
```doughnut {labels=percent legend=right hl=製造業 colors=primary,secondary,#8FB8B5,#B9C4CB,#DDE3E7}
,製造業,卸・小売,建設・不動産,サービス業,その他
売上構成,31,24,18,15,12
```
- 製造業 31%
- 卸・小売 24%
- 建設・不動産 18%
- サービス業 15%
- その他 12%

# 3年間のプロダクト計画
@timeline dir=h marks=num
## 2027年度
在庫管理と請求書の自動照合をリリース
## 2028年度 {.accent}
AIによる資金繰り予測を全プランに搭載
## 2029年度
業種別テンプレートを30業種に拡大
@end
> 各年度の第1四半期に大型リリース、第3四半期に改善リリース

# 競合との比較
```table {widths=3:2:2:2:2 align=lrrrr hl=北斗クラウド .zebra}
会社,月額,導入日数,サポート満足度,API連携数
北斗クラウド,"9,800円",3日,92%,120
A社,"12,000円",10日,85%,80
B社,"7,500円",5日,78%,45
```
> 北斗クラウドは導入日数・満足度・API連携数で首位

# 価格改定の方針
@2x2
## 改定内容 {icon=tag .focal}
- 2027年10月からスタンダードプランを9,800円から10,800円へ
## 既存顧客 {icon=shield}
- 既存顧客は12か月間据え置き
## 年間契約 {icon=refresh}
- 年間契約の割引率を10%から15%へ拡大
## 影響 {icon=warning}
- 解約率への影響は+0.2ptと想定し、サポート体制で吸収する
??? 価格は小幅に上げつつ既存顧客を守る設計で、解約率への影響は限定的と見ています。

# 組織の変更
@iconlist cols=2 fill=surface noemph
- icon=user **カスタマーサクセス部** カスタマーサクセス部を営業本部から独立させ、2027年7月に発足
- icon=brain **AI開発室** AI開発室を新設、2027年度中に20名体制
- icon=flag **地方拠点** 地方拠点（福岡・札幌）を営業所から支社へ格上げ
- icon=target **執行役員** 執行役員にCS担当を1名追加

# 主なリスクと対策
```table {widths=1:1 align=ll header=1 hl=採用難 .zebra}
リスク,対策
大手の参入による価格競争,業種特化機能で差別化
採用難,リファラル採用比率を40%へ、年収テーブル改定
セキュリティ事故,ISMAP取得を2028年度に完了
為替・クラウド費用の上昇,複数クラウド契約で年5%の原価低減
```

# 投資配分（3年間 合計150億円）
```bar {labels=on hl=プロダクト開発 colors=primary,secondary,#8FB8B5,#B9C4CB legend=none fmt="0"}
,プロダクト開発,営業・マーケティング,人材採用・育成,セキュリティ・基盤
億円,70,40,25,15
```
- プロダクト開発 70億円
- 営業・マーケティング 40億円
- 人材採用・育成 25億円
- セキュリティ・基盤 15億円

# 採用計画
```column {hl=うちエンジニア labels=on legend=bottom colors=#B9C4CB,primary}
,2027年度,2028年度,2029年度
全体,120,150,180
うちエンジニア,60,80,90
```
- 2027年度 120名（うちエンジニア60名）
- 2028年度 150名（うちエンジニア80名）
- 2029年度 180名（うちエンジニア90名）
- 女性管理職比率を2029年度に25%へ（2026年度 14%）

# お客様の声
@quote align=center noemph defaults
style: quote.size=40 quote.mark.color=secondary
> 「月末の締め作業が3日から半日になった。現場が自分で使えるのが一番の違いです」
> — 株式会社三浦製作所 経理部長

# 地域展開
@timeline dir=h marks=num
## 2027年度
福岡・札幌で地域密着の導入支援を開始
## 2028年度
名古屋・広島に拠点を追加
## 2029年度 {.accent}
台湾で日系企業向けに提供開始
@end
> 各拠点で地元の会計事務所と提携し、紹介経由の契約を全体の30%へ

# 取締役会への依頼事項
@rows noemph defaults
1. 中期経営計画の承認
2. 投資枠150億円の承認
3. 価格改定（2027年10月実施）の承認
4. 組織変更（CS部独立・AI開発室新設）の承認
??? 以上4点について本日ご承認をいただき、2027年度の実行に移りたいと考えています。
