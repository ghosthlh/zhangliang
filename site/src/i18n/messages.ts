import type { Locale, NewsCategoryKey, ResponsibilityTopicId, StoreStatus } from '../data/types.ts';
import type { ContactField, ContactType } from '../site/contact.ts';
import type { LayoutPageKey } from '../site/routes.ts';

export const localeLabels: Record<Locale, string> = {
  ja: '日本語',
  en: 'English',
  'zh-CN': '简体中文',
};

export interface Messages {
  siteName: string;
  sampleFlag: string;
  localNote: string;
  skip: string;
  languageNavLabel: string;
  navLabel: string;
  footerNavLabel: string;
  breadcrumbLabel: string;
  tocLabel: string;
  empty: string;
  numbersEmpty: string;
  socialStatus: string;
  contactStatus: string;
  allergyStatus: string;
  regionLabel: string;
  statusLabel: string;
  mapLabel: string;
  nav: {
    home: string;
    menu: string;
    about: string;
    stores: string;
    sustainability: string;
    news: string;
    contact: string;
    privacy: string;
    terms: string;
    menuToggle: string;
  };
  sections: {
    soup: string;
    kodawari: string;
    howto: string;
    story: string;
    stores: string;
    news: string;
    social: string;
    responsibility: string;
    contact: string;
    menuSoup: string;
    zukan: string;
    allergy: string;
    brand: string;
    history: string;
    socialAction: string;
    company: string;
    numbers: string;
  };
  meta: Record<LayoutPageKey, { title: string; description: string }>;
  headings: Record<LayoutPageKey, string>;
  notFound: { message: string; home: string };
  media: {
    hero: { caption: string };
    bowl: { caption: string };
  };
  howto: { summary: string; steps: readonly [string, string, string] };
  storeStatus: Record<StoreStatus, string>;
  storesPage: {
    mapTitle: string;
    mapPending: string;
    regionNav: string;
    showAll: string;
    openings: string;
  };
  responsibility: {
    mediaCaption: string;
    longformPending: string;
    topics: Record<ResponsibilityTopicId, string>;
  };
  newsPage: {
    all: string;
    categories: Record<NewsCategoryKey, string>;
    backToList: string;
    related: string;
    articleDate: string;
    categoryLabel: string;
    storeLabel: string;
    readAll: string;
    responsibilityLink: string;
  };
  contactFranchise: string;
  contactClosed: string;
  contactDrill: {
    intro: string;
    sampleHint: string;
    scriptOff: string;
    requiredNote: string;
    typeLabel: string;
    typePlaceholder: string;
    nameLabel: string;
    readingLabel: string;
    emailLabel: string;
    phoneLabel: string;
    companyLabel: string;
    messageLabel: string;
    demoLabel: string;
    demoShort: string;
    fillSample: string;
    review: string;
    back: string;
    finish: string;
    confirmTitle: string;
    companyEmpty: string;
    demoYes: string;
    done: string;
    types: Record<ContactType, string>;
    errors: Record<ContactField, string>;
    samples: {
      name: string;
      reading: string;
      email: string;
      phone: string;
      company: string;
      message: string;
    };
  };
  policy: {
    pendingPrivacy: string;
    pendingTerms: string;
  };
}

export const messages: Record<Locale, Messages> = {
  ja: {
    siteName: '飲食店のプレビュー',
    sampleFlag: '架空のサンプル',
    localNote: 'このページはローカル確認用です。',
    skip: '本文へ移動',
    languageNavLabel: '言語',
    navLabel: '主要ナビゲーション',
    footerNavLabel: 'フッター',
    breadcrumbLabel: 'パンくず',
    tocLabel: 'ページ内の項目',
    empty: '現在、公開できる情報はありません。',
    numbersEmpty: '公開できる数字、範囲、出典、集計日はまだありません。',
    socialStatus: 'ソーシャルリンクの行き先は未設定です。',
    contactStatus: '加盟窓口と連絡先は未設定です。',
    allergyStatus: 'アレルギー情報は未掲載です。',
    regionLabel: '地域',
    statusLabel: '状態',
    mapLabel: '地図',
    nav: {
      home: 'ホーム',
      menu: 'メニュー',
      about: 'ブランド',
      stores: '店舗',
      sustainability: '社会への取り組み',
      news: 'お知らせ',
      contact: '加盟とお問い合わせ',
      privacy: 'プライバシーポリシー',
      terms: '利用規約',
      menuToggle: 'メニューの項目',
    },
    sections: {
      soup: 'スープ',
      kodawari: '食材とこだわり',
      howto: '食べ方',
      story: 'ブランドストーリー',
      stores: '店舗',
      news: 'お知らせ',
      social: 'ソーシャル',
      responsibility: '社会への取り組み',
      contact: '加盟とお問い合わせ',
      menuSoup: 'スープ',
      zukan: '食材図鑑',
      allergy: 'アレルギー',
      brand: 'ブランド紹介',
      history: '沿革',
      socialAction: '社会への取り組み',
      company: '会社情報',
      numbers: '数字',
    },
    meta: {
      home: {
        title: '飲食店のプレビュー',
        description: '飲食店のローカルプレビューです。ページ構成の確認に使います。',
      },
      menu: {
        title: 'メニュー｜飲食店のプレビュー',
        description: 'スープ、食材図鑑、食べ方、アレルギー情報の掲載枠です。',
      },
      about: {
        title: 'ブランド｜飲食店のプレビュー',
        description: 'ブランド紹介、沿革、社会への取り組み、会社情報の掲載枠です。',
      },
      stores: {
        title: '店舗｜飲食店のプレビュー',
        description: '店舗情報の掲載枠です。',
      },
      sustainability: {
        title: '社会への取り組み｜飲食店のプレビュー',
        description: '社会への取り組みの掲載枠です。',
      },
      news: {
        title: 'お知らせ｜飲食店のプレビュー',
        description: 'お知らせの掲載枠です。',
      },
      notFound: {
        title: 'ページが見つかりません｜飲食店のプレビュー',
        description: '指定したアドレスのページは見つかりませんでした。',
      },
      contact: {
        title: 'お問い合わせ｜飲食店のプレビュー',
        description: '連絡窓口はまだ有効になっていません。このページは送信できません。',
      },
      privacy: {
        title: 'プライバシーポリシー｜飲食店のプレビュー',
        description: 'プライバシーポリシーの本文は未提供です。承認前の仮置きで、効力のある条文ではありません。',
      },
      terms: {
        title: '利用規約｜飲食店のプレビュー',
        description: '利用規約の本文は未提供です。承認前の仮置きで、効力のある条文ではありません。',
      },
    },
    headings: {
      home: '飲食店のプレビュー',
      menu: 'メニュー',
      about: 'ブランド',
      stores: '店舗',
      sustainability: '社会への取り組み',
      news: 'お知らせ',
      notFound: 'ページが見つかりません',
      contact: 'お問い合わせ',
      privacy: 'プライバシーポリシー',
      terms: '利用規約',
    },
    notFound: {
      message: 'お探しのページは見つかりませんでした。アドレスをご確認ください。',
      home: 'トップページへ戻る',
    },
    media: {
      hero: { caption: 'メインビジュアル（後で差し替える仮枠）' },
      bowl: { caption: '丼のシーン（後で差し替える仮枠）' },
    },
    howto: {
      summary: 'スープと具材を確認し、熱いうちに食べる想定です。',
      steps: ['スープを選ぶ', '具材を加える', '熱いうちに食べる'],
    },
    storeStatus: {
      open: '営業中',
      planned: '開業予定',
      closed: '閉店',
      unknown: '未確認',
    },
    storesPage: {
      mapTitle: '地図',
      mapPending: '地図の画面、店舗マーカー、緯度と経度はまだ接続していません。',
      regionNav: '地域',
      showAll: 'すべての地域',
      openings: '新しい店舗のお知らせ',
    },
    responsibility: {
      mediaCaption: '図版は未接続の仮枠です。',
      longformPending: '詳しい文章はまだありません。',
      topics: {
        'food-safety': '食と安心',
        environment: '環境',
        community: '地域と人',
      },
    },
    newsPage: {
      all: 'すべて',
      categories: {
        opening: '新しい店舗',
        product: '商品',
        event: 'イベント',
        responsibility: '社会への取り組み',
        media: 'メディア',
      },
      backToList: '一覧へ戻る',
      related: '関連するお知らせ',
      articleDate: '記事の日付',
      categoryLabel: '分類',
      storeLabel: '関連する店舗',
      readAll: 'お知らせ一覧',
      responsibilityLink: '取り組みに関するお知らせ',
    },
    contactFranchise: '加盟の連絡ページ',
    contactClosed: 'このページでは入力、確認、送信はできません。',
    contactDrill: {
      intro: 'これはローカルの演習です。内容は送信されず、保存されません。正式な窓口ではありません。',
      sampleHint: '架空のサンプルを使ってください。架空の顧客、demo@example.invalid、000-0000-0000 を自動で入れられます。',
      scriptOff: 'スクリプトが無効です。説明は読めますが、入力や送信はできません。',
      requiredNote: '種類、名前、よみがな、メール、電話、内容、演習説明の確認は必須です。会社名は任意です。実在の個人情報は入れないでください。',
      typeLabel: '種類',
      typePlaceholder: '選択してください',
      nameLabel: '名前',
      readingLabel: 'よみがな',
      emailLabel: 'メール',
      phoneLabel: '電話',
      companyLabel: '会社名',
      messageLabel: '内容',
      demoLabel: '上の演習説明を読みました。これはプライバシーポリシーへの同意ではありません。',
      demoShort: '演習説明',
      fillSample: '架空のサンプルを入れる',
      review: '確認へ',
      back: '修正に戻る',
      finish: '演習を終える',
      confirmTitle: '入力内容の確認',
      companyEmpty: '未入力',
      demoYes: '演習説明を確認済み',
      done: '演習は完了しました。内容は送信していません。',
      types: {
        'store-product': '店舗・商品',
        franchise: '加盟',
        property: '物件の提案',
        'media-other': 'メディア・その他',
      },
      errors: {
        type: '種類を選んでください。',
        name: '名前を入力してください。',
        reading: 'よみがなを入力してください。',
        email: 'メールの形式を確認してください。',
        phone: '電話を入力してください。',
        message: '内容を入力してください。',
        demoRead: '演習説明の確認が必要です。',
      },
      samples: {
        name: '架空の顧客',
        reading: 'かくうのこきゃく',
        email: 'demo@example.invalid',
        phone: '000-0000-0000',
        company: '架空の会社',
        message: '架空の確認用です。送信しません。',
      },
    },
    policy: {
      pendingPrivacy: 'プライバシーポリシーの本文は未提供です。承認前の仮置きで、効力のある条文ではありません。',
      pendingTerms: '利用規約の本文は未提供です。承認前の仮置きで、効力のある条文ではありません。',
    },
  },
  'zh-CN': {
    siteName: '餐饮品牌预览',
    sampleFlag: '虚构示例',
    localNote: '此页仅用于本地确认。',
    skip: '跳到主要内容',
    languageNavLabel: '语言',
    navLabel: '主导航',
    footerNavLabel: '页脚',
    breadcrumbLabel: '面包屑',
    tocLabel: '页内目录',
    empty: '目前没有可展示的信息。',
    numbersEmpty: '目前没有可公布的数字、范围、出处或统计日期。',
    socialStatus: '社交链接的目的地尚未提供。',
    contactStatus: '加盟窗口和联系方式尚未提供。',
    allergyStatus: '过敏原信息尚未公布。',
    regionLabel: '地区',
    statusLabel: '状态',
    mapLabel: '地图',
    nav: {
      home: '首页',
      menu: '菜单',
      about: '品牌',
      stores: '门店',
      sustainability: '社会责任',
      news: '资讯',
      contact: '加盟与联系',
      privacy: '隐私政策',
      terms: '使用条款',
      menuToggle: '菜单栏目',
    },
    sections: {
      soup: '汤底',
      kodawari: '食材与品牌卖点',
      howto: '吃法',
      story: '品牌故事',
      stores: '门店',
      news: '新闻',
      social: '社交',
      responsibility: '社会责任',
      contact: '加盟与联系',
      menuSoup: '汤底',
      zukan: '食材图鉴',
      allergy: '过敏原',
      brand: '品牌简介',
      history: '沿革',
      socialAction: '社会行动',
      company: '公司信息',
      numbers: '数字',
    },
    meta: {
      home: {
        title: '餐饮品牌预览',
        description: '餐饮品牌的本地预览，用于确认页面结构。',
      },
      menu: {
        title: '菜单｜餐饮品牌预览',
        description: '汤底、食材图鉴、吃法和过敏原信息的页面框架。',
      },
      about: {
        title: '品牌｜餐饮品牌预览',
        description: '品牌简介、沿革、社会行动和公司信息的页面框架。',
      },
      stores: {
        title: '门店｜餐饮品牌预览',
        description: '门店信息的页面框架。',
      },
      sustainability: {
        title: '社会责任｜餐饮品牌预览',
        description: '社会责任内容的页面框架。',
      },
      news: {
        title: '资讯｜餐饮品牌预览',
        description: '资讯的页面框架。',
      },
      notFound: {
        title: '页面未找到｜餐饮品牌预览',
        description: '没有找到这个地址对应的页面。',
      },
      contact: {
        title: '联系｜餐饮品牌预览',
        description: '联系渠道尚未启用。此页不能发送内容。',
      },
      privacy: {
        title: '隐私政策｜餐饮品牌预览',
        description: '隐私政策正文尚未提供。这是未经批准的占位，不是已经生效的条款。',
      },
      terms: {
        title: '使用条款｜餐饮品牌预览',
        description: '使用条款正文尚未提供。这是未经批准的占位，不是已经生效的条款。',
      },
    },
    headings: {
      home: '餐饮品牌预览',
      menu: '菜单',
      about: '品牌',
      stores: '门店',
      sustainability: '社会责任',
      news: '资讯',
      notFound: '页面未找到',
      contact: '联系',
      privacy: '隐私政策',
      terms: '使用条款',
    },
    notFound: {
      message: '没有找到这个页面。请确认地址。',
      home: '返回首页',
    },
    media: {
      hero: { caption: '主视觉（稍后替换的占位）' },
      bowl: { caption: '碗的场景（稍后替换的占位）' },
    },
    howto: {
      summary: '先确认汤底和食材，再趁热食用。',
      steps: ['选择汤底', '加入食材', '趁热食用'],
    },
    storeStatus: {
      open: '营业中',
      planned: '即将开业',
      closed: '已关闭',
      unknown: '状态未确认',
    },
    storesPage: {
      mapTitle: '地图',
      mapPending: '地图画面、门店标记和经纬度尚未接入。',
      regionNav: '地区',
      showAll: '全部地区',
      openings: '新店预告',
    },
    responsibility: {
      mediaCaption: '图示尚未接入。',
      longformPending: '详细正文尚未提供。',
      topics: {
        'food-safety': '食与安心',
        environment: '环境',
        community: '地区与人',
      },
    },
    newsPage: {
      all: '全部',
      categories: {
        opening: '新店',
        product: '商品',
        event: '活动',
        responsibility: '社会责任',
        media: '媒体',
      },
      backToList: '返回列表',
      related: '相关资讯',
      articleDate: '文章日期',
      categoryLabel: '分类',
      storeLabel: '相关门店',
      readAll: '资讯列表',
      responsibilityLink: '相关社会责任资讯',
    },
    contactFranchise: '加盟联系页',
    contactClosed: '此页不能填写、确认或发送。',
    contactDrill: {
      intro: '这是本地演练。内容不会发送，也不会保存。这里不是正式联系渠道。',
      sampleHint: '请使用虚构样例。可以自动填入虚构顾客、demo@example.invalid、000-0000-0000。',
      scriptOff: '脚本未启用。可以阅读说明，但不能填写或发送。',
      requiredNote: '类型、姓名、读音、邮箱、电话、内容和已阅读演练说明为必填。公司可选。请不要填写真实个人信息。',
      typeLabel: '类型',
      typePlaceholder: '请选择',
      nameLabel: '姓名',
      readingLabel: '读音',
      emailLabel: '邮箱',
      phoneLabel: '电话',
      companyLabel: '公司',
      messageLabel: '内容',
      demoLabel: '我已阅读上面的演练说明。这不是对隐私政策的同意。',
      demoShort: '演练说明',
      fillSample: '填入虚构样例',
      review: '前往确认',
      back: '返回修改',
      finish: '结束演练',
      confirmTitle: '确认填写内容',
      companyEmpty: '未填写',
      demoYes: '已阅读演练说明',
      done: '演练已完成，内容未发送',
      types: {
        'store-product': '门店／商品',
        franchise: '加盟',
        property: '物件提案',
        'media-other': '媒体／其他',
      },
      errors: {
        type: '请选择类型。',
        name: '请填写姓名。',
        reading: '请填写读音。',
        email: '请检查邮箱格式。',
        phone: '请填写电话。',
        message: '请填写内容。',
        demoRead: '请确认已阅读演练说明。',
      },
      samples: {
        name: '虚构顾客',
        reading: '虚构读音',
        email: 'demo@example.invalid',
        phone: '000-0000-0000',
        company: '虚构公司',
        message: '这是虚构的演练内容，不会发送。',
      },
    },
    policy: {
      pendingPrivacy: '隐私政策正文尚未提供。这是未经批准的占位，不是已经生效的条款。',
      pendingTerms: '使用条款正文尚未提供。这是未经批准的占位，不是已经生效的条款。',
    },
  },
  en: {
    siteName: 'Restaurant preview',
    sampleFlag: 'Fictional sample',
    localNote: 'This page is for local review.',
    skip: 'Skip to content',
    languageNavLabel: 'Language',
    navLabel: 'Primary',
    footerNavLabel: 'Footer',
    breadcrumbLabel: 'Breadcrumb',
    tocLabel: 'On this page',
    empty: 'Nothing is available to show.',
    numbersEmpty: 'No published figure, scope, source, or count date is available.',
    socialStatus: 'Social destinations are not available yet.',
    contactStatus: 'Franchise and contact channels are not available yet.',
    allergyStatus: 'Allergen information is not published.',
    regionLabel: 'Region',
    statusLabel: 'Status',
    mapLabel: 'Map',
    nav: {
      home: 'Home',
      menu: 'Menu',
      about: 'Brand',
      stores: 'Stores',
      sustainability: 'Responsibility',
      news: 'News',
      contact: 'Franchise and contact',
      privacy: 'Privacy policy',
      terms: 'Terms of use',
      menuToggle: 'Menu sections',
    },
    sections: {
      soup: 'Soup',
      kodawari: 'Ingredients',
      howto: 'How to eat',
      story: 'Brand story',
      stores: 'Stores',
      news: 'News',
      social: 'Social',
      responsibility: 'Responsibility',
      contact: 'Franchise and contact',
      menuSoup: 'Soup',
      zukan: 'Ingredient guide',
      allergy: 'Allergens',
      brand: 'Brand',
      history: 'History',
      socialAction: 'Responsibility',
      company: 'Company',
      numbers: 'Figures',
    },
    meta: {
      home: {
        title: 'Restaurant preview',
        description: 'A local preview of the restaurant site, used to check the page structure.',
      },
      menu: {
        title: 'Menu｜Restaurant preview',
        description: 'A frame for soup, the ingredient guide, how to eat, and allergen information.',
      },
      about: {
        title: 'Brand｜Restaurant preview',
        description: 'A frame for the brand, history, responsibility, and company information.',
      },
      stores: {
        title: 'Stores｜Restaurant preview',
        description: 'A frame for store information.',
      },
      sustainability: {
        title: 'Responsibility｜Restaurant preview',
        description: 'A frame for responsibility content.',
      },
      news: {
        title: 'News｜Restaurant preview',
        description: 'A frame for news.',
      },
      notFound: {
        title: 'Page not found｜Restaurant preview',
        description: 'No page was found at this address.',
      },
      contact: {
        title: 'Contact｜Restaurant preview',
        description: 'Contact channels are not enabled. This page cannot send anything.',
      },
      privacy: {
        title: 'Privacy policy｜Restaurant preview',
        description: 'Privacy policy text has not been provided. This is an unapproved placeholder, not a binding policy.',
      },
      terms: {
        title: 'Terms of use｜Restaurant preview',
        description: 'Terms text has not been provided. This is an unapproved placeholder, not a binding agreement.',
      },
    },
    headings: {
      home: 'Restaurant preview',
      menu: 'Menu',
      about: 'Brand',
      stores: 'Stores',
      sustainability: 'Responsibility',
      news: 'News',
      notFound: 'Page not found',
      contact: 'Contact',
      privacy: 'Privacy policy',
      terms: 'Terms of use',
    },
    notFound: {
      message: 'That page was not found. Check the address.',
      home: 'Back to home',
    },
    media: {
      hero: { caption: 'Hero image placeholder' },
      bowl: { caption: 'Bowl scene placeholder' },
    },
    howto: {
      summary: 'Check the soup and ingredients, then eat it while it is hot.',
      steps: ['Choose a soup', 'Add ingredients', 'Eat it while hot'],
    },
    storeStatus: {
      open: 'Open',
      planned: 'Planned',
      closed: 'Closed',
      unknown: 'Not confirmed',
    },
    storesPage: {
      mapTitle: 'Map',
      mapPending: 'The map view, store markers, and coordinates are not connected.',
      regionNav: 'Regions',
      showAll: 'All regions',
      openings: 'New store notes',
    },
    responsibility: {
      mediaCaption: 'Illustration placeholder. Not connected.',
      longformPending: 'A longer text is not available yet.',
      topics: {
        'food-safety': 'Food and care',
        environment: 'Environment',
        community: 'Places and people',
      },
    },
    newsPage: {
      all: 'All',
      categories: {
        opening: 'New stores',
        product: 'Products',
        event: 'Events',
        responsibility: 'Responsibility',
        media: 'Media',
      },
      backToList: 'Back to the list',
      related: 'Related news',
      articleDate: 'Article date',
      categoryLabel: 'Category',
      storeLabel: 'Related store',
      readAll: 'News list',
      responsibilityLink: 'Responsibility news',
    },
    contactFranchise: 'Franchise contact page',
    contactClosed: 'This page cannot be filled in, confirmed, or sent.',
    contactDrill: {
      intro: 'This is a local rehearsal. Nothing is sent or stored. This is not a real contact channel.',
      sampleHint: 'Use a fictional sample. You can fill in a fictional customer, demo@example.invalid, and 000-0000-0000.',
      scriptOff: 'Script is off. You can read this note, but you cannot fill in or send anything.',
      requiredNote: 'Type, name, reading, email, phone, message, and the rehearsal note are required. Company is optional. Do not enter real personal information.',
      typeLabel: 'Type',
      typePlaceholder: 'Select',
      nameLabel: 'Name',
      readingLabel: 'Reading',
      emailLabel: 'Email',
      phoneLabel: 'Phone',
      companyLabel: 'Company',
      messageLabel: 'Message',
      demoLabel: 'I read the rehearsal note above. This is not consent to a privacy policy.',
      demoShort: 'Rehearsal note',
      fillSample: 'Fill fictional sample',
      review: 'Review',
      back: 'Back to edit',
      finish: 'Finish rehearsal',
      confirmTitle: 'Review what you entered',
      companyEmpty: 'Left blank',
      demoYes: 'Rehearsal note read',
      done: 'The rehearsal is complete. Nothing was sent.',
      types: {
        'store-product': 'Store or product',
        franchise: 'Franchise',
        property: 'Property proposal',
        'media-other': 'Media or other',
      },
      errors: {
        type: 'Select a type.',
        name: 'Enter a name.',
        reading: 'Enter a reading.',
        email: 'Check the email format.',
        phone: 'Enter a phone number.',
        message: 'Enter a message.',
        demoRead: 'Confirm that you read the rehearsal note.',
      },
      samples: {
        name: 'Fictional customer',
        reading: 'Fictional reading',
        email: 'demo@example.invalid',
        phone: '000-0000-0000',
        company: 'Fictional company',
        message: 'This is fictional rehearsal text. It will not be sent.',
      },
    },
    policy: {
      pendingPrivacy: 'Privacy policy text has not been provided. This is an unapproved placeholder, not a binding policy.',
      pendingTerms: 'Terms text has not been provided. This is an unapproved placeholder, not a binding agreement.',
    },
  },
};
