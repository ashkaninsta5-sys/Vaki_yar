import React, { useMemo, useState } from "react";
import {
  SafeAreaView,
  ScrollView,
  StatusBar,
  StyleSheet,
  Text,
  TextInput,
  TouchableOpacity,
  View
} from "react-native";

const NAVY = "#101B2D";
const GOLD = "#C7A45A";
const INK = "#172235";
const MUTED = "#718096";
const LINE = "#E7EAF0";
const BG = "#F5F6F8";

const copy = {
  fa: {
    brand: "وکیل‌یار",
    tagline: "دانش حقوقی، مستند و قابل پیگیری",
    home: "خانه",
    search: "جست‌وجو",
    library: "کتابخانه",
    profile: "حساب کاربری",
    welcome: "پژوهش حقوقی،
با دقت و اطمینان بیشتر",
    intro: "قوانین، آرای قضایی و منابع معتبر را در یک فضای منظم جست‌وجو و مطالعه کنید.",
    quick: "دسترسی سریع",
    lawSearch: "جست‌وجوی قوانین",
    lawSearchSub: "جست‌وجو در مواد و مقررات",
    caseReview: "تحلیل پرونده",
    caseReviewSub: "فضای آماده‌سازی تحلیل حقوقی",
    saved: "منابع ذخیره‌شده",
    savedSub: "کتابخانه پژوهش شما",
    recent: "آخرین فعالیت‌ها",
    emptyActivity: "هنوز فعالیتی ثبت نشده است.",
    searchTitle: "جست‌وجوی حقوقی",
    searchHint: "عنوان قانون، شماره ماده یا عبارت را وارد کنید",
    searchNote: "با اتصال پایگاه داده، نتایج مستند در این بخش نمایش داده می‌شوند.",
    libraryTitle: "کتابخانه حقوقی",
    libraryNote: "منابع پس از اتصال پایگاه داده و ثبت اسناد معتبر در این بخش قرار می‌گیرند.",
    profileTitle: "حساب کاربری",
    profileNote: "ورود و نقش‌های کاربری در مرحله اتصال سرویس احراز هویت فعال می‌شوند.",
    language: "English",
    status: "نسخه آزمایشی",
    disclaimer: "این نسخه نمایشی است. تا زمان اتصال منابع معتبر، هیچ متن قانونی یا نتیجه تحلیل به‌عنوان محتوای تأییدشده ارائه نمی‌شود.",
    coming: "در حال آماده‌سازی",
    backHome: "بازگشت به خانه"
  },
  en: {
    brand: "Vaki-Yar",
    tagline: "Documented and traceable legal knowledge",
    home: "Home",
    search: "Search",
    library: "Library",
    profile: "Profile",
    welcome: "Legal research,
with greater clarity",
    intro: "Search and study legislation, judicial decisions and trusted sources in one organized space.",
    quick: "Quick access",
    lawSearch: "Legal search",
    lawSearchSub: "Search articles and regulations",
    caseReview: "Case analysis",
    caseReviewSub: "Prepare a structured legal analysis",
    saved: "Saved sources",
    savedSub: "Your research library",
    recent: "Recent activity",
    emptyActivity: "No activity yet.",
    searchTitle: "Legal search",
    searchHint: "Enter a law, article number or phrase",
    searchNote: "Verified results will appear here after the database is connected.",
    libraryTitle: "Legal library",
    libraryNote: "Sources will appear here after the database is connected and verified documents are added.",
    profileTitle: "Your account",
    profileNote: "Sign-in and role-based access will be enabled when authentication is connected.",
    language: "فارسی",
    status: "Preview build",
    disclaimer: "This is a preview. No legal text or analysis is presented as verified until trusted sources are connected.",
    coming: "Coming soon",
    backHome: "Back to home"
  }
};

function ActionCard({ icon, title, subtitle, onPress }) {
  return (
    <TouchableOpacity accessibilityRole="button" onPress={onPress} style={styles.actionCard}>
      <View style={styles.actionIcon}><Text style={styles.actionIconText}>{icon}</Text></View>
      <View style={styles.actionCopy}>
        <Text style={styles.actionTitle}>{title}</Text>
        <Text style={styles.actionSubtitle}>{subtitle}</Text>
      </View>
      <Text style={styles.chevron}>‹</Text>
    </TouchableOpacity>
  );
}

export default function App() {
  const [language, setLanguage] = useState("fa");
  const [tab, setTab] = useState("home");
  const [query, setQuery] = useState("");
  const t = copy[language];
  const isFa = language === "fa";

  const pageTitle = useMemo(() => ({
    home: t.brand,
    search: t.searchTitle,
    library: t.libraryTitle,
    profile: t.profileTitle
  }[tab]), [tab, t]);

  const renderHome = () => (
    <>
      <View style={styles.hero}>
        <View style={styles.heroTop}>
          <View style={styles.eyebrow}><View style={styles.eyebrowDot} /><Text style={styles.eyebrowText}>{t.status}</Text></View>
          <Text style={styles.heroMark}>§</Text>
        </View>
        <Text style={[styles.heroTitle, isFa && styles.rtl]}>{t.welcome}</Text>
        <Text style={[styles.heroBody, isFa && styles.rtl]}>{t.intro}</Text>
        <View style={styles.goldRule} />
      </View>
      <Text style={[styles.sectionTitle, isFa && styles.rtl]}>{t.quick}</Text>
      <ActionCard icon="⌕" title={t.lawSearch} subtitle={t.lawSearchSub} onPress={() => setTab("search")} />
      <ActionCard icon="⚖" title={t.caseReview} subtitle={t.caseReviewSub} onPress={() => setTab("library")} />
      <ActionCard icon="▤" title={t.saved} subtitle={t.savedSub} onPress={() => setTab("library")} />
      <Text style={[styles.sectionTitle, isFa && styles.rtl]}>{t.recent}</Text>
      <View style={styles.emptyCard}><Text style={styles.emptyText}>{t.emptyActivity}</Text></View>
    </>
  );

  const renderSearch = () => (
    <View style={styles.panel}>
      <Text style={[styles.panelTitle, isFa && styles.rtl]}>{t.searchTitle}</Text>
      <TextInput
        accessibilityLabel={t.searchHint}
        value={query}
        onChangeText={setQuery}
        placeholder={t.searchHint}
        placeholderTextColor="#929BA8"
        textAlign={isFa ? "right" : "left"}
        style={styles.searchInput}
        returnKeyType="search"
      />
      <View style={styles.infoBox}><Text style={[styles.infoText, isFa && styles.rtl]}>{t.searchNote}</Text></View>
    </View>
  );

  const renderLibrary = () => (
    <View style={styles.panel}>
      <Text style={[styles.panelTitle, isFa && styles.rtl]}>{t.libraryTitle}</Text>
      <View style={styles.largeEmpty}><Text style={styles.largeEmptyIcon}>▤</Text><Text style={styles.coming}>{t.coming}</Text><Text style={[styles.emptyText, isFa && styles.rtl]}>{t.libraryNote}</Text></View>
    </View>
  );

  const renderProfile = () => (
    <View style={styles.panel}>
      <Text style={[styles.panelTitle, isFa && styles.rtl]}>{t.profileTitle}</Text>
      <View style={styles.profileMark}><Text style={styles.profileMarkText}>و</Text></View>
      <Text style={[styles.profileBrand, isFa && styles.rtl]}>{t.brand}</Text>
      <Text style={[styles.emptyText, isFa && styles.rtl]}>{t.profileNote}</Text>
      <TouchableOpacity onPress={() => setLanguage(isFa ? "en" : "fa")} style={styles.languageButton}><Text style={styles.languageText}>{t.language}</Text></TouchableOpacity>
    </View>
  );

  const nav = [
    ["home", "⌂", t.home],
    ["search", "⌕", t.search],
    ["library", "▤", t.library],
    ["profile", "◉", t.profile]
  ];

  return (
    <SafeAreaView style={styles.safe}>
      <StatusBar barStyle="light-content" backgroundColor={NAVY} />
      <View style={styles.header}>
        <View style={styles.brandLockup}>
          <View style={styles.brandMark}><Text style={styles.brandMarkText}>و</Text></View>
          <View><Text style={styles.brandName}>{t.brand}</Text><Text style={styles.brandTag}>{t.tagline}</Text></View>
        </View>
        <TouchableOpacity accessibilityRole="button" onPress={() => setLanguage(isFa ? "en" : "fa")} style={styles.langPill}><Text style={styles.langPillText}>{isFa ? "EN" : "فا"}</Text></TouchableOpacity>
      </View>
      <ScrollView style={styles.scroll} contentContainerStyle={styles.content}>
        <Text style={[styles.pageTitle, isFa && styles.rtl]}>{pageTitle}</Text>
        {tab === "home" ? renderHome() : tab === "search" ? renderSearch() : tab === "library" ? renderLibrary() : renderProfile()}
        <Text style={[styles.disclaimer, isFa && styles.rtl]}>{t.disclaimer}</Text>
      </ScrollView>
      <View style={styles.tabBar}>
        {nav.map(([key, icon, label]) => (
          <TouchableOpacity key={key} accessibilityRole="button" accessibilityState={{ selected: tab === key }} onPress={() => setTab(key)} style={styles.tabItem}>
            <Text style={[styles.tabIcon, tab === key && styles.tabIconActive]}>{icon}</Text>
            <Text style={[styles.tabLabel, tab === key && styles.tabLabelActive]}>{label}</Text>
          </TouchableOpacity>
        ))}
      </View>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  safe: { flex: 1, backgroundColor: BG },
  header: { minHeight: 76, backgroundColor: NAVY, paddingHorizontal: 18, paddingVertical: 12, flexDirection: "row", alignItems: "center", justifyContent: "space-between" },
  brandLockup: { flexDirection: "row", alignItems: "center", gap: 10 },
  brandMark: { width: 42, height: 42, borderRadius: 13, backgroundColor: GOLD, alignItems: "center", justifyContent: "center" },
  brandMarkText: { color: NAVY, fontSize: 24, fontWeight: "900" },
  brandName: { color: "#FFFFFF", fontSize: 19, fontWeight: "800", textAlign: "left" },
  brandTag: { color: "#D6DCE5", fontSize: 10, marginTop: 3, textAlign: "left" },
  langPill: { borderWidth: 1, borderColor: "#697487", borderRadius: 20, paddingHorizontal: 13, paddingVertical: 8, minWidth: 44, alignItems: "center" },
  langPillText: { color: "#FFFFFF", fontWeight: "700", fontSize: 12 },
  scroll: { flex: 1 },
  content: { padding: 18, paddingBottom: 28 },
  pageTitle: { fontSize: 22, fontWeight: "800", color: INK, marginBottom: 16, textAlign: "left" },
  rtl: { textAlign: "right", writingDirection: "rtl" },
  hero: { backgroundColor: NAVY, borderRadius: 22, padding: 22, marginBottom: 24, overflow: "hidden" },
  heroTop: { flexDirection: "row", alignItems: "center", justifyContent: "space-between" },
  eyebrow: { flexDirection: "row", alignItems: "center", gap: 7, backgroundColor: "#26354A", borderRadius: 20, paddingHorizontal: 10, paddingVertical: 6 },
  eyebrowDot: { width: 6, height: 6, borderRadius: 4, backgroundColor: GOLD },
  eyebrowText: { color: "#E6D5B2", fontSize: 10, fontWeight: "700" },
  heroMark: { color: "#526078", fontSize: 42, fontWeight: "300" },
  heroTitle: { color: "#FFFFFF", fontSize: 27, lineHeight: 39, fontWeight: "900", marginTop: 14, textAlign: "left" },
  heroBody: { color: "#D7DEE8", fontSize: 13, lineHeight: 23, marginTop: 10, textAlign: "left" },
  goldRule: { width: 54, height: 3, backgroundColor: GOLD, borderRadius: 2, marginTop: 20 },
  sectionTitle: { color: INK, fontSize: 17, fontWeight: "800", marginBottom: 12, marginTop: 2, textAlign: "left" },
  actionCard: { backgroundColor: "#FFFFFF", borderRadius: 16, borderWidth: 1, borderColor: LINE, padding: 14, flexDirection: "row", alignItems: "center", marginBottom: 10, minHeight: 76 },
  actionIcon: { width: 44, height: 44, borderRadius: 13, backgroundColor: "#F4EFE4", alignItems: "center", justifyContent: "center" },
  actionIconText: { color: NAVY, fontSize: 25, fontWeight: "700" },
  actionCopy: { flex: 1, marginHorizontal: 12 },
  actionTitle: { color: INK, fontSize: 14, fontWeight: "800", textAlign: "left" },
  actionSubtitle: { color: MUTED, fontSize: 11, marginTop: 5, textAlign: "left" },
  chevron: { color: GOLD, fontSize: 26, fontWeight: "700" },
  emptyCard: { backgroundColor: "#FFFFFF", borderRadius: 15, borderWidth: 1, borderColor: LINE, padding: 20, alignItems: "center" },
  emptyText: { color: MUTED, fontSize: 12, lineHeight: 21, textAlign: "center", marginTop: 8 },
  panel: { backgroundColor: "#FFFFFF", borderRadius: 18, padding: 18, borderWidth: 1, borderColor: LINE },
  panelTitle: { color: INK, fontSize: 18, fontWeight: "800", marginBottom: 16, textAlign: "left" },
  searchInput: { borderWidth: 1, borderColor: "#D9DEE7", borderRadius: 12, paddingHorizontal: 14, paddingVertical: 13, color: INK, fontSize: 14, minHeight: 50 },
  infoBox: { backgroundColor: "#F5F2EB", borderRadius: 12, padding: 14, marginTop: 14 },
  infoText: { color: "#62543A", fontSize: 12, lineHeight: 21, textAlign: "left" },
  largeEmpty: { alignItems: "center", paddingVertical: 30 },
  largeEmptyIcon: { color: GOLD, fontSize: 42 },
  coming: { color: NAVY, fontWeight: "800", marginTop: 12 },
  profileMark: { width: 66, height: 66, borderRadius: 22, backgroundColor: NAVY, alignItems: "center", justifyContent: "center", alignSelf: "center", marginTop: 8 },
  profileMarkText: { color: GOLD, fontSize: 32, fontWeight: "900" },
  profileBrand: { color: INK, fontWeight: "800", fontSize: 18, textAlign: "center", marginTop: 12 },
  languageButton: { borderWidth: 1, borderColor: GOLD, borderRadius: 12, padding: 13, alignItems: "center", marginTop: 20, minHeight: 48 },
  languageText: { color: NAVY, fontWeight: "800" },
  disclaimer: { color: "#7D8795", fontSize: 10, lineHeight: 18, marginTop: 22, textAlign: "left" },
  tabBar: { flexDirection: "row", backgroundColor: "#FFFFFF", borderTopWidth: 1, borderTopColor: LINE, paddingTop: 8, paddingBottom: 8, justifyContent: "space-around" },
  tabItem: { flex: 1, alignItems: "center", justifyContent: "center", minHeight: 50, gap: 3 },
  tabIcon: { color: "#98A1AE", fontSize: 20 },
  tabIconActive: { color: GOLD },
  tabLabel: { color: "#8B95A3", fontSize: 10, fontWeight: "600" },
  tabLabelActive: { color: NAVY, fontWeight: "800" }
});