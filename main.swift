import AppKit
import ServiceManagement
import SwiftUI

// MARK: - İçerik

struct Metin: Codable {
    let arapca, turkce, ingilizce, kaynak, kaynak_en, kaynak_ar: String

    func ceviri(_ dil: Dil) -> String? {
        switch dil {
        case .tr: turkce
        case .en: ingilizce
        case .ar: nil
        }
    }

    func kaynakMetni(_ dil: Dil) -> String {
        switch dil {
        case .tr: kaynak
        case .en: kaynak_en
        case .ar: kaynak_ar
        }
    }
}

struct Icerik: Codable { let ayetler, hadisler, dualar: [Metin] }

enum Dil: String, CaseIterable {
    case tr, en, ar

    static var varsayilan: Dil {
        for kod in Locale.preferredLanguages {
            let k = kod.lowercased()
            if k.hasPrefix("tr") { return .tr }
            if k.hasPrefix("en") { return .en }
            if k.hasPrefix("ar") { return .ar }
        }
        return .tr
    }

    var ad: String {
        switch self {
        case .tr: "Türkçe"
        case .en: "English"
        case .ar: "العربية"
        }
    }

    var locale: Locale {
        switch self {
        case .tr: Locale(identifier: "tr_TR")
        case .en: Locale(identifier: "en_US")
        case .ar: Locale(identifier: "ar")
        }
    }

    var yon: LayoutDirection { self == .ar ? .rightToLeft : .leftToRight }

    var uygulamaAdi: String {
        switch self {
        case .tr: "Günün Ayeti"
        case .en: "Verse of the Day"
        case .ar: "آية اليوم"
        }
    }

    var ayetBaslik: String {
        switch self {
        case .tr: "Ayet"
        case .en: "Verse"
        case .ar: "آية"
        }
    }

    var hadisBaslik: String {
        switch self {
        case .tr: "Hadis"
        case .en: "Hadith"
        case .ar: "حديث"
        }
    }

    var duaBaslik: String {
        switch self {
        case .tr: "Dua"
        case .en: "Supplication"
        case .ar: "دعاء"
        }
    }

    var bugun: String {
        switch self {
        case .tr: "Bugün"
        case .en: "Today"
        case .ar: "اليوم"
        }
    }

    var dilMenu: String {
        switch self {
        case .tr: "Dil"
        case .en: "Language"
        case .ar: "اللغة"
        }
    }

    var tasarimMenu: String {
        switch self {
        case .tr: "Tasarım"
        case .en: "Theme"
        case .ar: "التصميم"
        }
    }

    var sonrakiDil: String {
        switch self {
        case .tr: "Sonraki dil"
        case .en: "Next language"
        case .ar: "اللغة التالية"
        }
    }

    var sonrakiTasarim: String {
        switch self {
        case .tr: "Sonraki tasarım"
        case .en: "Next theme"
        case .ar: "التصميم التالي"
        }
    }

    var oncekiGun: String {
        switch self {
        case .tr: "Önceki gün"
        case .en: "Previous day"
        case .ar: "اليوم السابق"
        }
    }

    var sonrakiGun: String {
        switch self {
        case .tr: "Sonraki gün"
        case .en: "Next day"
        case .ar: "اليوم التالي"
        }
    }

    var kopyala: String {
        switch self {
        case .tr: "Kopyala"
        case .en: "Copy"
        case .ar: "نسخ"
        }
    }

    func kopyalaErisim(_ baslik: String) -> String {
        switch self {
        case .tr: "\(baslik) metnini kopyala"
        case .en: "Copy \(baslik)"
        case .ar: "نسخ \(baslik)"
        }
    }

    var boyutlandir: String {
        switch self {
        case .tr: "Boyutlandırmak için çek"
        case .en: "Drag to resize"
        case .ar: "اسحب لتغيير الحجم"
        }
    }

    var buyut: String {
        switch self {
        case .tr: "Büyüt"
        case .en: "Zoom In"
        case .ar: "تكبير"
        }
    }

    var kucult: String {
        switch self {
        case .tr: "Küçült"
        case .en: "Zoom Out"
        case .ar: "تصغير"
        }
    }

    var normalBoyut: String {
        switch self {
        case .tr: "Normal boyut"
        case .en: "Actual Size"
        case .ar: "الحجم الطبيعي"
        }
    }

    var arapcaGoster: String {
        switch self {
        case .tr: "Arapça metni göster"
        case .en: "Show Arabic text"
        case .ar: "إظهار النص العربي"
        }
    }

    var giristeBaslat: String {
        switch self {
        case .tr: "Mac açılınca başlat"
        case .en: "Launch at login"
        case .ar: "التشغيل عند بدء النظام"
        }
    }

    var kapat: String {
        switch self {
        case .tr: "Widget’ı kapat"
        case .en: "Quit Widget"
        case .ar: "إغلاق الأداة"
        }
    }

    func temaAdi(_ t: Tema) -> String {
        switch (self, t) {
        case (.tr, .cam): "Cam"
        case (.tr, .gece): "Gece ve altın"
        case (.tr, .mushaf): "Mushaf sayfası"
        case (.tr, .zumrut): "Zümrüt"
        case (.tr, .lale): "Lale"
        case (.en, .cam): "Glass"
        case (.en, .gece): "Night & Gold"
        case (.en, .mushaf): "Mushaf Page"
        case (.en, .zumrut): "Emerald"
        case (.en, .lale): "Tulip"
        case (.ar, .cam): "زجاج"
        case (.ar, .gece): "ليل وذهب"
        case (.ar, .mushaf): "صفحة مصحف"
        case (.ar, .zumrut): "زمرد"
        case (.ar, .lale): "توليب"
        }
    }
}

let icerik: Icerik = {
    let url = Bundle.main.url(forResource: "icerik", withExtension: "json")
        ?? URL(fileURLWithPath: CommandLine.arguments[0]).deletingLastPathComponent().appendingPathComponent("icerik.json")
    return try! JSONDecoder().decode(Icerik.self, from: Data(contentsOf: url))
}()

/// 2026-01-01'den bu yana geçen gün (yerel saat): içerik gece yarısı değişir.
func gunNo(_ d: Date) -> Int {
    let c = Calendar(identifier: .gregorian)
    let bas = c.date(from: DateComponents(year: 2026, month: 1, day: 1))!
    return c.dateComponents([.day], from: bas, to: c.startOfDay(for: d)).day!
}

/// Adım liste uzunluğuyla aralarında asal seçilir: liste bitmeden hiçbir metin tekrar etmez, art arda günler de aynı sureden gelmez.
func sec(_ l: [Metin], _ gun: Int, _ adim: Int) -> Metin {
    func obeb(_ a: Int, _ b: Int) -> Int { b == 0 ? a : obeb(b, a % b) }
    var a = adim
    while obeb(a, l.count) != 1 { a += 1 }
    let i = (gun * a) % l.count
    return l[i < 0 ? i + l.count : i]
}

final class Durum: ObservableObject {
    @Published var bugun = Date()
    @Published var kayma = 0
    @Published var dil = Dil(rawValue: UserDefaults.standard.string(forKey: "dil") ?? "") ?? Dil.varsayilan {
        didSet { UserDefaults.standard.set(dil.rawValue, forKey: "dil") }
    }
    @Published var arapca = UserDefaults.standard.object(forKey: "arapca") as? Bool ?? true {
        didSet { UserDefaults.standard.set(arapca, forKey: "arapca") }
    }
    @Published var tema = Tema(rawValue: UserDefaults.standard.string(forKey: "tema") ?? "") ?? .cam {
        didSet { UserDefaults.standard.set(tema.rawValue, forKey: "tema") }
    }
    /// Kullanıcının seçtiği boyut; `kisma` uzun günlerde widget ekrana sığsın diye geçici olarak küçültür.
    @Published private(set) var olcek = sinirla(UserDefaults.standard.double(forKey: "olcek"))
    @Published var kisma: CGFloat = 1
    var o: CGFloat { olcek * kisma }
    static func sinirla(_ x: Double) -> CGFloat { x == 0 ? 1 : min(max(x, 0.65), 1.8) }

    func olcekle(_ x: CGFloat) {
        kisma = 1; olcek = Self.sinirla(max(x, 0.01))
        UserDefaults.standard.set(Double(olcek), forKey: "olcek")
    }
    func onizle(_ t: Tema, _ dil: Dil = .tr) {
        _tema = Published(initialValue: t)
        _dil = Published(initialValue: dil)
    }
    func git(_ k: Int) { kisma = 1; kayma = k }
    func dilSec(_ yeni: Dil) { kisma = 1; dil = yeni }
    func sonrakiDil() { let l = Dil.allCases; dilSec(l[(l.firstIndex(of: dil)! + 1) % l.count]) }
    func sonrakiTema() { let l = Tema.allCases; tema = l[(l.firstIndex(of: tema)! + 1) % l.count] }

    var tarih: Date { Calendar.current.date(byAdding: .day, value: kayma, to: bugun)! }
    var ayet: Metin { sec(icerik.ayetler, gunNo(tarih), 71) }
    var hadis: Metin { sec(icerik.hadisler, gunNo(tarih), 50) }
    var dua: Metin { sec(icerik.dualar, gunNo(tarih), 34) }
}

// MARK: - Tasarımlar

let genislik: CGFloat = 380

enum Tema: String, CaseIterable {
    case cam, gece, mushaf, zumrut, lale
    var ad: String {
        switch self {
        case .cam: "Cam"
        case .gece: "Gece ve altın"
        case .mushaf: "Mushaf sayfası"
        case .zumrut: "Zümrüt"
        case .lale: "Lale"
        }
    }
    var zemin: [Color] {
        switch self {
        case .cam: [.clear]
        case .gece: [rgb(0x15203B), rgb(0x0B1224)]
        case .mushaf: [rgb(0xFBF4E2), rgb(0xF4EACF)]
        case .zumrut: [rgb(0x0F4A3C), rgb(0x09342B)]
        case .lale: [rgb(0x6B1F2E), rgb(0x47121E)]
        }
    }
    var yazi: Color {
        switch self {
        case .cam: .primary
        case .gece: rgb(0xE8ECF6)
        case .mushaf: rgb(0x2B2418)
        case .zumrut, .lale: rgb(0xF6EFDD)
        }
    }
    var arapcaRengi: Color {
        switch self {
        case .gece: rgb(0xF0D191)
        case .mushaf: rgb(0x1C1810)
        default: yazi
        }
    }
    var soluk: Color {
        switch self {
        case .cam: .secondary
        case .gece: rgb(0xA3AECA)
        case .mushaf: rgb(0x6E6046)
        case .zumrut: rgb(0xB5CFC2)
        case .lale: rgb(0xE0B9B8)
        }
    }
    var vurgu: Color {
        switch self {
        case .cam: camVurgu
        case .gece: rgb(0xE2B862)
        case .mushaf: rgb(0x1F6449)
        case .zumrut: rgb(0xE9CC86)
        case .lale: rgb(0xF3C27C)
        }
    }
}

func rgb(_ h: Int) -> Color {
    Color(red: Double(h >> 16 & 255) / 255, green: Double(h >> 8 & 255) / 255, blue: Double(h & 255) / 255)
}
let camVurgu = Color(nsColor: NSColor(name: nil) {
    $0.bestMatch(from: [.aqua, .darkAqua]) == .darkAqua
        ? NSColor(red: 0.90, green: 0.76, blue: 0.47, alpha: 1)
        : NSColor(red: 0.48, green: 0.33, blue: 0.04, alpha: 1)
})

struct Cam: NSViewRepresentable {
    func makeNSView(context: Context) -> NSVisualEffectView {
        let v = NSVisualEffectView()
        v.material = .hudWindow; v.blendingMode = .behindWindow; v.state = .active
        return v
    }
    func updateNSView(_ v: NSVisualEffectView, context: Context) {}
}

/// Sekiz köşeli yıldızlardan silik geometrik desen.
struct Yildizlar: View {
    let renk: Color, o: CGFloat
    var body: some View {
        Canvas { c, b in
            let a = 48 * o, r = 17 * o
            for y in stride(from: 0, through: b.height + a, by: a) {
                for x in stride(from: 0, through: b.width + a, by: a) {
                    for k in 0..<2 {
                        var p = Path()
                        for i in 0..<4 {
                            let t = Double(i) * .pi / 2 + Double(k) * .pi / 4
                            let n = CGPoint(x: x + r * cos(t), y: y + r * sin(t))
                            if i == 0 { p.move(to: n) } else { p.addLine(to: n) }
                        }
                        p.closeSubpath()
                        c.stroke(p, with: .color(renk), lineWidth: 0.8)
                    }
                }
            }
        }
    }
}

struct Zemin: View {
    let t: Tema, o: CGFloat, onizleme: Bool
    func kose(_ ic: CGFloat) -> some Shape { RoundedRectangle(cornerRadius: (18 - ic) * o, style: .continuous).inset(by: ic * o) }
    var body: some View {
        ZStack {
            if t == .cam { if !onizleme { Cam() } } else { LinearGradient(colors: t.zemin, startPoint: .top, endPoint: .bottom) }
            switch t {
            case .cam: EmptyView()
            case .gece: kose(0.75).stroke(t.vurgu.opacity(0.55), lineWidth: 1)
            case .mushaf:
                kose(5).stroke(t.vurgu.opacity(0.75), lineWidth: 1.6 * o)
                kose(8.5).stroke(rgb(0xB48A3C).opacity(0.8), lineWidth: 0.8 * o)
            case .zumrut: Yildizlar(renk: t.vurgu.opacity(0.09), o: o)
            case .lale: kose(6).stroke(t.vurgu.opacity(0.35), lineWidth: 1)
            }
        }
    }
}

// MARK: - Görünüm

/// `@State` makrosu tam Xcode ister; bu nesne yalnızca Komut Satırı Araçlarıyla da derlenir.
final class BolumDurumu: ObservableObject {
    @Published var ustunde = false
    @Published var kopyalandi = false
}

struct Bolum: View {
    let baslik: String, m: Metin, dil: Dil, arapca: Bool, t: Tema, o: CGFloat
    @StateObject private var s = BolumDurumu()

    var body: some View {
        VStack(alignment: .leading, spacing: 7 * o) {
            HStack {
                Text(baslik).font(.system(size: 12 * o, weight: .semibold)).foregroundStyle(t.vurgu)
                Spacer()
                Button(action: kopyala) {
                    Image(systemName: s.kopyalandi ? "checkmark" : "doc.on.doc").font(.system(size: 11 * o))
                }
                .buttonStyle(.plain).foregroundStyle(t.soluk)
                .opacity(s.ustunde || s.kopyalandi ? 1 : 0)
                .help(dil.kopyala).accessibilityLabel(dil.kopyalaErisim(baslik))
            }
            if arapca || dil == .ar {
                Text(m.arapca)
                    .font(.custom("GeezaPro", size: 19 * o)).lineSpacing(5 * o).foregroundStyle(t.arapcaRengi)
                    .multilineTextAlignment(.leading)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .environment(\.layoutDirection, .rightToLeft)
                    .fixedSize(horizontal: false, vertical: true)
            }
            if let ceviri = m.ceviri(dil) {
                Text(ceviri).font(.system(size: 13.5 * o)).lineSpacing(2.5 * o).foregroundStyle(t.yazi)
                    .fixedSize(horizontal: false, vertical: true)
            }
            Text(m.kaynakMetni(dil)).font(.system(size: 11 * o)).foregroundStyle(t.soluk)
        }
        .padding(.horizontal, 20 * o).padding(.vertical, 13 * o)
        .contentShape(Rectangle())
        .onHover { s.ustunde = $0 }
    }

    func kopyala() {
        let kaynak = m.kaynakMetni(dil)
        let icerikMetni: String
        if let ceviri = m.ceviri(dil) {
            icerikMetni = arapca ? "\(m.arapca)\n\n\(ceviri)\n(\(kaynak))" : "\(ceviri)\n(\(kaynak))"
        } else {
            icerikMetni = "\(m.arapca)\n(\(kaynak))"
        }
        NSPasteboard.general.clearContents()
        NSPasteboard.general.setString(icerikMetni, forType: .string)
        s.kopyalandi = true
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.2) { s.kopyalandi = false }
    }
}

/// Sağ alt köşe tutamağı: çekince bütün widget orantılı büyür veya küçülür.
struct Tutamak: NSViewRepresentable {
    let d: Durum
    final class V: NSView {
        var d: Durum!
        private var bas = NSPoint.zero, ilk: CGFloat = 1
        override var mouseDownCanMoveWindow: Bool { false }
        override func acceptsFirstMouse(for event: NSEvent?) -> Bool { true }
        override func resetCursorRects() { addCursorRect(bounds, cursor: .frameResize(position: .bottomRight, directions: .all)) }
        override func mouseDown(with e: NSEvent) { bas = NSEvent.mouseLocation; ilk = d.o }
        override func mouseDragged(with e: NSEvent) {
            let p = NSEvent.mouseLocation
            d.olcekle(ilk + ((p.x - bas.x) + (bas.y - p.y)) / 2 / genislik)
        }
    }
    func makeNSView(context: Context) -> V { let v = V(); v.d = d; return v }
    func updateNSView(_ v: V, context: Context) {}
}

struct Widget: View {
    @ObservedObject var d: Durum
    var onizleme = false
    var body: some View {
        let t = d.tema, o = d.o
        VStack(spacing: 0) {
            HStack(spacing: 8 * o) {
                Text(d.tarih.formatted(.dateTime.day().month(.wide).weekday(.wide).locale(d.dil.locale)))
                    .font(.system(size: 13 * o, weight: .semibold)).foregroundStyle(t.yazi)
                    .lineLimit(1).minimumScaleFactor(0.85)
                Spacer()
                if d.kayma != 0 { Button(d.dil.bugun) { d.git(0) }.font(.system(size: 11 * o)) }
                simge("globe", d.dil.sonrakiDil, o) { d.sonrakiDil() }
                simge("paintpalette", d.dil.sonrakiTasarim, o) { d.sonrakiTema() }
                simge(d.dil == .ar ? "chevron.right" : "chevron.left", d.dil.oncekiGun, o) { d.git(d.kayma - 1) }
                simge(d.dil == .ar ? "chevron.left" : "chevron.right", d.dil.sonrakiGun, o) { d.git(d.kayma + 1) }
            }
            .buttonStyle(.plain).foregroundStyle(t.soluk)
            .padding(.horizontal, 20 * o).padding(.top, 15 * o).padding(.bottom, 9 * o)
            cizgi(t, o)
            Bolum(baslik: d.dil.ayetBaslik, m: d.ayet, dil: d.dil, arapca: d.arapca, t: t, o: o)
            cizgi(t, o)
            Bolum(baslik: d.dil.hadisBaslik, m: d.hadis, dil: d.dil, arapca: d.arapca, t: t, o: o)
            cizgi(t, o)
            Bolum(baslik: d.dil.duaBaslik, m: d.dua, dil: d.dil, arapca: d.arapca, t: t, o: o)
        }
        .environment(\.layoutDirection, d.dil.yon)
        .padding(.bottom, 4 * o)
        .frame(width: genislik * o)
        .fixedSize(horizontal: false, vertical: true)
        .background { Zemin(t: t, o: o, onizleme: onizleme) }
        .overlay(alignment: .bottomTrailing) {
            Image(systemName: "arrow.down.right").font(.system(size: 9 * o, weight: .semibold)).foregroundStyle(t.soluk)
                .padding(13 * o).accessibilityHidden(true)
            if !onizleme { Tutamak(d: d).frame(width: 34 * o, height: 34 * o).help(d.dil.boyutlandir) }
        }
        .environment(\.layoutDirection, .leftToRight)
        .clipShape(RoundedRectangle(cornerRadius: 18 * o, style: .continuous))
    }
    func simge(_ ad: String, _ ne: String, _ o: CGFloat, _ is_: @escaping () -> Void) -> some View {
        Button(action: is_) { Image(systemName: ad).font(.system(size: 12.5 * o)).frame(width: 20 * o, height: 20 * o).contentShape(Rectangle()) }
            .help(ne).accessibilityLabel(ne)
    }
    func cizgi(_ t: Tema, _ o: CGFloat) -> some View {
        Rectangle().fill(t.soluk.opacity(0.25)).frame(height: 1).padding(.horizontal, 20 * o)
    }
}

// MARK: - Pencere

final class Pencere: NSPanel {
    override var canBecomeKey: Bool { true }
    var buyut: ((CGFloat) -> Void)?
    override func magnify(with e: NSEvent) { buyut?(e.magnification) }
}

final class Uygulama: NSObject, NSApplicationDelegate, NSMenuDelegate {
    let durum = Durum()
    var pencere: Pencere!
    var ev: NSHostingView<AnyView>!

    func applicationDidFinishLaunching(_ n: Notification) {
        let kok = Widget(d: durum)
            .onGeometryChange(for: CGSize.self, of: { $0.size }) { [weak self] in self?.boyutla($0) }
            .onChange(of: durum.dil) { [weak self] _, yeni in self?.pencere?.title = yeni.uygulamaAdi }
        ev = NSHostingView(rootView: AnyView(kok))
        ev.sizingOptions = []

        pencere = Pencere(contentRect: NSRect(x: 0, y: 0, width: genislik * durum.o, height: 600),
                          styleMask: [.borderless, .nonactivatingPanel], backing: .buffered, defer: false)
        pencere.isOpaque = false
        pencere.backgroundColor = .clear
        pencere.hasShadow = true
        pencere.hidesOnDeactivate = false
        pencere.isMovableByWindowBackground = true
        pencere.title = durum.dil.uygulamaAdi
        // Masaüstü simgelerinin hemen üstünde, bütün uygulama pencerelerinin altında durur.
        pencere.level = NSWindow.Level(rawValue: Int(CGWindowLevelForKey(.desktopIconWindow)) + 1)
        pencere.collectionBehavior = [.canJoinAllSpaces, .stationary, .ignoresCycle]
        pencere.contentView = ev
        pencere.buyut = { [durum] in durum.olcekle(durum.o * (1 + $0)) }
        let menu = NSMenu(); menu.delegate = self; ev.menu = menu

        ev.layoutSubtreeIfNeeded()
        yerlestir()
        pencere.orderFrontRegardless()
        NotificationCenter.default.addObserver(self, selector: #selector(tasindi), name: NSWindow.didMoveNotification, object: pencere)

        // Gün değişimi: gece yarısı, uykudan uyanma ve saat değişikliği.
        for ad in [NSNotification.Name.NSCalendarDayChanged, .NSSystemClockDidChange, .NSSystemTimeZoneDidChange] {
            NotificationCenter.default.addObserver(self, selector: #selector(tazele), name: ad, object: nil)
        }
        NSWorkspace.shared.notificationCenter.addObserver(self, selector: #selector(tazele), name: NSWorkspace.didWakeNotification, object: nil)
        NotificationCenter.default.addObserver(self, selector: #selector(ekranDegisti), name: NSApplication.didChangeScreenParametersNotification, object: nil)
    }

    @objc func tazele() {
        DispatchQueue.main.async {
            if !Calendar.current.isDateInToday(self.durum.bugun) { self.durum.bugun = Date(); self.durum.git(0) }
        }
    }

    /// Kayıtlı sol üst köşeye, yoksa ekranın sağ üstüne koyar; ekran dışında kalmasına izin vermez.
    func yerlestir() {
        let kayit = UserDefaults.standard.string(forKey: "konum").map(NSPointFromString)
        let ekran = NSScreen.screens.first { s in kayit.map { s.frame.contains(NSPoint(x: $0.x + 20, y: $0.y - 20)) } ?? false } ?? NSScreen.main ?? NSScreen.screens[0]
        let a = ekran.visibleFrame, h = pencere.frame.height, g = pencere.frame.width
        var p = kayit ?? NSPoint(x: a.maxX - g - 20, y: a.maxY - 20)
        p.x = min(max(p.x, a.minX), a.maxX - g)
        p.y = min(max(p.y, a.minY + min(h, a.height)), a.maxY)
        pencere.setFrameTopLeftPoint(p)
    }

    func boyutla(_ b: CGSize) {
        guard b.height > 0 else { return }
        let sinir = (pencere.screen ?? NSScreen.main ?? NSScreen.screens[0]).visibleFrame.height
        if b.height > sinir + 1 {
            DispatchQueue.main.async { self.durum.kisma = self.durum.kisma * sinir / b.height * 0.995 }
        }
        let f = pencere.frame
        guard abs(b.height - f.height) > 0.5 || abs(b.width - f.width) > 0.5 else { return }
        pencere.setFrame(NSRect(x: f.minX, y: f.maxY - b.height, width: b.width, height: b.height), display: true)
        yerlestir()
        pencere.invalidateShadow()
    }

    @objc func ekranDegisti() { durum.kisma = 1; yerlestir() }
    @objc func tasindi() {
        // Yalnızca kullanıcının sürüklemesini kaydet.
        guard NSEvent.pressedMouseButtons & 1 == 1 else { return }
        UserDefaults.standard.set(NSStringFromPoint(NSPoint(x: pencere.frame.minX, y: pencere.frame.maxY)), forKey: "konum")
    }

    func menuNeedsUpdate(_ menu: NSMenu) {
        menu.removeAllItems()
        let d = durum.dil
        func ekle(_ ad: String, _ s: Selector, _ acik: Bool = false) {
            let i = NSMenuItem(title: ad, action: s, keyEquivalent: ""); i.target = self; i.state = acik ? .on : .off
            menu.addItem(i)
        }
        let dm = NSMenu()
        for dil in Dil.allCases {
            let i = NSMenuItem(title: dil.ad, action: #selector(dilSec), keyEquivalent: "")
            i.target = self; i.representedObject = dil.rawValue; i.state = durum.dil == dil ? .on : .off
            dm.addItem(i)
        }
        let ds = NSMenuItem(title: d.dilMenu, action: nil, keyEquivalent: ""); ds.submenu = dm; menu.addItem(ds)
        let tm = NSMenu()
        for t in Tema.allCases {
            let i = NSMenuItem(title: d.temaAdi(t), action: #selector(temaSec), keyEquivalent: "")
            i.target = self; i.representedObject = t.rawValue; i.state = durum.tema == t ? .on : .off
            tm.addItem(i)
        }
        let ts = NSMenuItem(title: d.tasarimMenu, action: nil, keyEquivalent: ""); ts.submenu = tm; menu.addItem(ts)
        ekle(d.buyut, #selector(buyut)); ekle(d.kucult, #selector(kucult)); ekle(d.normalBoyut, #selector(normal))
        menu.addItem(.separator())
        if durum.dil != .ar {
            ekle(d.arapcaGoster, #selector(arapcaDegistir), durum.arapca)
        }
        ekle(d.giristeBaslat, #selector(girisDegistir), SMAppService.mainApp.status == .enabled)
        menu.addItem(.separator())
        ekle(d.kapat, #selector(kapat))
    }
    @objc func dilSec(_ i: NSMenuItem) { durum.dilSec(Dil(rawValue: i.representedObject as! String)!) }
    @objc func temaSec(_ i: NSMenuItem) { durum.tema = Tema(rawValue: i.representedObject as! String)! }
    @objc func buyut() { durum.olcekle(durum.o + 0.1) }
    @objc func kucult() { durum.olcekle(durum.o - 0.1) }
    @objc func normal() { durum.olcekle(1) }
    @objc func arapcaDegistir() { durum.kisma = 1; durum.arapca.toggle() }
    @objc func girisDegistir() {
        do {
            if SMAppService.mainApp.status == .enabled { try SMAppService.mainApp.unregister() } else { try SMAppService.mainApp.register() }
        } catch { NSAlert(error: error).runModal() }
    }
    @objc func kapat() { NSApp.terminate(nil) }
}

// MARK: - Başlangıç

@MainActor func resim(_ v: some View, _ yol: String) {
    let r = ImageRenderer(content: v); r.scale = 2
    let png = NSBitmapImageRep(cgImage: r.cgImage!).representation(using: .png, properties: [:])!
    try! png.write(to: URL(fileURLWithPath: yol))
}

/// Geliştirme kontrolü: `GununAyeti --kontrol <klasör>` en uzun günü bulur ve görünümü PNG olarak yazar.
@MainActor func kontrol(_ klasor: String) {
    func boy(_ l: [Metin], _ dil: Dil) -> (CGFloat, Metin) {
        l.map { m in (NSHostingView(rootView: Bolum(baslik: dil.ayetBaslik, m: m, dil: dil, arapca: true, t: .gece, o: 1).frame(width: genislik)).fittingSize.height, m) }.max { $0.0 < $1.0 }!
    }
    for dil in Dil.allCases {
        let e = [boy(icerik.ayetler, dil), boy(icerik.hadisler, dil), boy(icerik.dualar, dil)]
        print(dil.rawValue, "en uzun bölümler:", e.map { "\($0.1.kaynakMetni(dil))=\(Int($0.0))" }, "toplam ≈", Int(e.map(\.0).reduce(45, +)))
    }
    for (ad, l, a) in [("ayet", icerik.ayetler, 71), ("hadis", icerik.hadisler, 50), ("dua", icerik.dualar, 34)] {
        let tam = l.allSatisfy { !$0.arapca.isEmpty && !$0.turkce.isEmpty && !$0.ingilizce.isEmpty && !$0.kaynak.isEmpty && !$0.kaynak_en.isEmpty && !$0.kaynak_ar.isEmpty }
        print(ad, "tam tur:", Set((0..<l.count).map { sec(l, $0, a).arapca }).count == l.count, "geçmiş gün:", !sec(l, -5, a).turkce.isEmpty, "tüm diller dolu:", tam)
    }
    let ds = Tema.allCases.map { t in let d = Durum(); d.onizle(t); return d }
    resim(HStack(alignment: .top, spacing: 24) {
        ForEach(0..<ds.count, id: \.self) { i in
            VStack(spacing: 14) {
                Text("\(i + 1). \(ds[i].dil.temaAdi(ds[i].tema))").font(.system(size: 17, weight: .semibold)).foregroundStyle(.white)
                Widget(d: ds[i], onizleme: true).background(RoundedRectangle(cornerRadius: 18).fill(Color(white: 0.17)))
            }
        }
    }.padding(28).background(rgb(0x4B5563)).environment(\.colorScheme, .dark), "\(klasor)/tasarimlar.png")
}

let uyg = NSApplication.shared
if let i = CommandLine.arguments.firstIndex(of: "--kontrol") {
    MainActor.assumeIsolated { kontrol(CommandLine.arguments[i + 1]) }
    exit(0)
}
// `--baslangic-ac`: Mac açılınca başlatmayı açar, durumu yazar ve çıkar.
if CommandLine.arguments.contains("--baslangic-ac") {
    do { try SMAppService.mainApp.register() } catch { print("hata:", error) }
    print("durum:", SMAppService.mainApp.status.rawValue, "(1 = açık, 2 = onay bekliyor)")
    exit(0)
}
let temsilci = Uygulama()
uyg.delegate = temsilci
uyg.setActivationPolicy(.accessory)
uyg.run()
