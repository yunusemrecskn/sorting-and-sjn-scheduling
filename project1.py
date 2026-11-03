"""
Algoritma Analizi I — Proje 1
Gerçek İş Yüklerinde Sıralama ve Zamanlama

============================================================
ÖĞRENCİ ŞABLONU — TODO ile işaretli bölümleri doldurun
============================================================

Öğrenci Adı: Yunus Emre Coşkun
Öğrenci No:  2021221055

Yönergeler:
    1. Dosyada "TODO" arayın — tamamlamanız gereken 5 bölüm var.
    2. TODO bölümleri dışındaki hiçbir kodu DEĞİŞTİRMEYİN.
    3. Gerçeklemelerinizde Python'un yerleşik sort() veya sorted() fonksiyonlarını KULLANMAYIN.
    4. Sonuçlarınızı görmek için bu dosyayı çalıştırın: python student_template.py
"""

import time
import math
import random
import csv
import os

# matplotlib'i içe aktarmayı dene; kurulu değilse çizim adımı atlanır
try:
    import matplotlib
    matplotlib.use("Agg")  # Etkileşimsiz arka uç kullan
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except Exception:
    HAS_MATPLOTLIB = False
    print("WARNING: matplotlib not installed. Plots will be skipped.")
    print("Install with: pip install matplotlib\n")


# ============================================================
# BÖLÜM 0: Veri Seti Üretimi ve Yükleme (HAZIR — DEĞİŞTİRMEYİN)
# ============================================================

def generate_cpu_workload(n=5000, filename="cpu_workload.csv"):
    """
    Gerçekçi bir CPU iş yükü veri seti üretir.
    Görev süreleri log-normal dağılım izler (gerçek sistemlerde yaygındır).
    """
    random.seed(42)
    tasks = []

    for i in range(n):
        # Log-normal dağılım: işlerin çoğu kısa, çok azı çok uzun
        duration = math.exp(random.gauss(2.0, 1.5))  # milisaniye
        duration = max(0.1, min(duration, 10000))      # [0.1, 10000] ms aralığına kırp

        priority = random.choice(["low", "medium", "high"])
        arrival_time = i * random.uniform(0.5, 2.0)    # kademeli varışlar

        tasks.append({
            "task_id": f"T{i+1:04d}",
            "duration_ms": round(duration, 2),
            "priority": priority,
            "arrival_time": round(arrival_time, 2)
        })

    # CSV dosyasına kaydet
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=tasks[0].keys())
        writer.writeheader()
        writer.writerows(tasks)

    print(f"  Generated {n} tasks → {filename}")
    return tasks


def load_dataset(filename="cpu_workload.csv"):
    """Görev veri setini yükler ve ön işler."""
    tasks = []
    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            tasks.append({
                "id": row["task_id"],
                "duration": float(row["duration_ms"]),
                "priority": row["priority"],
                "arrival": float(row["arrival_time"])
            })

    print(f"  Loaded {len(tasks)} tasks")
    print(f"  Duration range: {min(t['duration'] for t in tasks):.2f} – "
          f"{max(t['duration'] for t in tasks):.2f} ms")
    print(f"  Mean duration: {sum(t['duration'] for t in tasks) / len(tasks):.2f} ms")

    return tasks


def extract_durations(tasks):
    """Sıralama için görev sürelerini çıkarır."""
    return [t["duration"] for t in tasks]


# ============================================================
# BÖLÜM 1: Doğrulama Aracı (HAZIR — DEĞİŞTİRMEYİN)
# ============================================================

def test_sorting(sort_func, name):
    """Bir sıralama fonksiyonunu çeşitli girdilerde test eder."""
    test_cases = [
        ([], "empty"),
        ([1], "single"),
        ([1, 2, 3, 4, 5], "sorted"),
        ([5, 4, 3, 2, 1], "reverse"),
        ([3, 1, 4, 1, 5, 9, 2, 6], "random"),
        ([random.randint(0, 100) for _ in range(1000)], "large random"),
    ]

    all_passed = True
    for arr, desc in test_cases:
        result = sort_func(arr)
        expected = sorted(arr)
        passed = result == expected
        status = "✓" if passed else "✗"
        print(f"    {status} {name} on {desc} (n={len(arr)})")
        if not passed:
            all_passed = False
            print(f"      Expected: {expected[:10]}...")
            print(f"      Got:      {result[:10]}...")

    return all_passed


# ============================================================
# BÖLÜM 2: SIRALAMA ALGORİTMALARI (TODO — BUNLARI SİZ GERÇEKLEYECEKSİNİZ)
# ============================================================

def insertion_sort(arr):
    """
    Diziyi Insertion Sort ile sıralar.

    Zaman:  O(n²) en kötü/ortalama, O(n) en iyi (neredeyse sıralı girdi)
    Bellek: O(1) — yerinde (in-place)
    Kararlı (stable): Evet

    Argümanlar:
        arr: karşılaştırılabilir elemanlardan oluşan liste
    Döndürür:
        sıralanmış liste (yeni bir kopya; orijinal listeyi DEĞİŞTİRMEYİN)

    İpucu:
        - Dersteki sözde kod 1 tabanlı indeksleme kullanır.
        - Python 0 tabanlı indeksleme kullanır — buna göre uyarlayın.
        - Temel fikir: key_val'dan büyük elemanları bir sağa kaydırın,
          sonra key_val'ı doğru konumuna yerleştirin.

    Örnek:
        >>> insertion_sort([5, 3, 8, 1, 2])
        [1, 2, 3, 5, 8]
    """
    arr = arr.copy()  # Orijinali değiştirme

    # ============================================================
    # TODO 1: Insertion Sort'u gerçekleyin (15 puan)
    #
    # Sözde kod (dersten):
    #   for i = 1 to len(arr)-1:
    #       key = arr[i]
    #       j = i - 1
    #       while j >= 0 and arr[j] > key:
    #           arr[j+1] = arr[j]
    #           j = j - 1
    #       arr[j+1] = key
    #
    # Unutmayın: arr'ın sıralanmış kopyasını döndürün
    # ============================================================

#benim yaptığım kısım başlangıcı 

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # keyden büyükleri sırayla kaydırdım
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        # keyi boşluğa ekledim
        arr[j + 1] = key

    return arr
#benim yaptığım kısım bitişi

def merge_sort(arr):
    """
    Diziyi Merge Sort ile sıralar (özyinelemeli böl-ve-yönet).

    Zaman:  Tüm durumlarda O(n log n)
    Bellek: O(n) ek bellek
    Kararlı (stable): Evet

    Argümanlar:
        arr: karşılaştırılabilir elemanlardan oluşan liste
    Döndürür:
        yeni sıralı liste

    İpucu:
        - Temel durum: uzunluğu 0 veya 1 olan diziler zaten sıralıdır.
        - Diziyi ikiye bölün, her yarıyı özyinelemeli olarak sıralayın,
          sonra sıralı iki yarıyı birleştirin.
        - Asıl işi merge() yardımcı fonksiyonu yapar.

    Örnek:
        >>> merge_sort([5, 3, 8, 1, 2])
        [1, 2, 3, 5, 8]
    """

    # ============================================================
    # TODO 2: Merge Sort'u gerçekleyin (15 puan)
    #
    # Sözde kod (dersten):
    #   if len(arr) <= 1:
    #       return arr.copy()
    #
    #   mid = len(arr) // 2
    #   left = merge_sort(arr[:mid])
    #   right = merge_sort(arr[mid:])
    #   return merge(left, right)
    #
    # Aşağıdaki merge() yardımcı fonksiyonunu da gerçeklemeniz gerekiyor.
    # ============================================================

#benim yaptığım kısım başlangıcı

    # 0 veya 1 elemanlı liste
    if len(arr) <= 1:
        return arr.copy()

    # diziyi ortadan ikiye ayırdım
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # birleştirdim
    return merge(left, right)

#benim yaptığım kısım bitişi


def merge(left, right):
    """
    Sıralı iki listeyi tek bir sıralı listede birleştirir.

    Argümanlar:
        left:  sıralı liste
        right: sıralı liste
    Döndürür:
        birleştirilmiş sıralı liste

    İpucu:
        - 0'dan başlayan iki işaretçi (i, j) kullanın.
        - left[i] ile right[j]'yi karşılaştırın, küçük olanı sonuca ekleyin.
        - Listelerden biri bittiğinde, diğerinde kalanların hepsini ekleyin.
    """
    result = []
    i = j = 0

    # ============================================================
    # TODO 2 (devam): merge yardımcı fonksiyonunu gerçekleyin
    #
    # İki listenin elemanlarını karşılaştırarak birleştirilmiş sonucu
    # oluşturun. Ana döngüden sonra, hangi listede eleman kaldıysa
    # kalan elemanları ekleyin.
    # ============================================================

#benim yaptığım kısım başlangıcı

    # iki listenin başındaki küçük elemanı aldım
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Listelerden biri bitti diğeri zaten okey
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1

    return result

#benim yaptığım kısım bitişi


# ============================================================
# BÖLÜM 3: SJN ZAMANLAMASI (TODO — BUNU SİZ GERÇEKLEYECEKSİNİZ)
# ============================================================

def sjn_schedule(tasks, sort_func):
    """
    Verilen sıralama fonksiyonunu kullanarak bir SJN (Shortest Job Next)
    zamanlaması üretir.

    Argümanlar:
        tasks: 'id', 'duration', 'priority', 'arrival' anahtarlarına sahip sözlüklerden oluşan liste
        sort_func: kullanılacak sıralama fonksiyonu (insertion_sort veya merge_sort)
    Döndürür:
        schedule: süreye göre sıralanmış görev listesi
        metrics: zamanlama performans metriklerini içeren sözlük

    Hesaplanacaklar:
        - avg_wait_time: bir görevin başlamadan önce ortalama bekleme süresi
        - avg_turnaround: varıştan tamamlanmaya kadar geçen ortalama süre
        - max_turnaround: en büyük tamamlanma (turnaround) süresi
        - total_makespan: tüm görevlerin tamamlanması için geçen toplam süre

    İpucu:
        - Süreleri çıkarın, sıralayın, sonra görevleri buna göre yeniden dizin.
        - i. görevin bekleme süresi = kendisinden önceki tüm görevlerin süreleri toplamı.
        - Turnaround = bekleme süresi + görevin kendi süresi.
    """

    # ============================================================
    # TODO 3: SJN zamanlamasını gerçekleyin (15 puan)
    #
    # Adımlar:
    #   1. Görevlerin sürelerini çıkarın
    #   2. Süreleri sort_func ile sıralayın
    #   3. Zamanlamayı oluşturun (görevleri sıralı sürelere göre yeniden dizin)
    #      İpucu: doğru indeks sıralamasını elde etmek için
    #            sorted(range(len(tasks)), key=lambda i: tasks[i]["duration"])
    #            kullanabilirsiniz (sorted()'ı YALNIZCA bu indeks eşlemesi için
    #            kullanabilirsiniz — süreleri sizin sort_func'ınız sıralamalıdır)
    #   4. Zamanlama metriklerini hesaplayın:
    #      - Zamanlama üzerinde ilerleyerek current_time'ı biriktirin
    #      - her görevin bekleme süresi = görev başlamadan önceki current_time
    #      - her görevin turnaround süresi = current_time + görevin süresi
    #   5. (schedule, metrics) döndürün
    #
    # Ayrıca: SJN metriklerini FIFO (orijinal sıra) zamanlamasıyla
    #         karşılaştırın ve SJN zamanlamasındaki ilk 10 görevi yazdırın.
    # ============================================================

    schedule = []
    metrics = {
        "avg_wait_time": 0,
        "avg_turnaround": 0,
        "max_turnaround": 0,
        "total_makespan": 0,
    }
#benim yaptığım kısım başlangıcı

    n = len(tasks)
    if n == 0:
        return schedule, metrics

    # 1-2. Süreleri çıkar ve sort_func ile sıraladık ve her süreyi çift olarak sıraladım
    # hem süreleri sıralama fonksiyonu sıralar hem de sorted() kullandım.
    # küçük indeks önce gelir ve yazdırdım
    durations = extract_durations(tasks)
    pairs = [(durations[k], k) for k in range(n)]
    sorted_pairs = sort_func(pairs)

    # süreye göre dizdim
    schedule = [tasks[k] for _, k in sorted_pairs]

    # Metrikleri hesaplamaları burada
    current_time = 0
    total_wait = 0
    total_turnaround = 0
    max_turnaround = 0
    for task in schedule:
        wait_time = current_time                    # başlamadan önce beklenen süre(w3schooldan öğrendim)
        turnaround = current_time + task["duration"]  # bitiş anı (youtubedan öğrendim)
        total_wait += wait_time
        total_turnaround += turnaround
        if turnaround > max_turnaround:
            max_turnaround = turnaround
        current_time = turnaround

    metrics = {
        "avg_wait_time": total_wait / n,
        "avg_turnaround": total_turnaround / n,
        "max_turnaround": max_turnaround,
        "total_makespan": current_time,
    }

    # SJN zamanlamasındaki ilk 10 görevi yazdırdım
    print(f"    SJN schedule — first {min(10, n)} tasks "
          f"(sorted with {getattr(sort_func, '__name__', 'sort_func')}):")
    print(f"      {'#':>3} | {'Task ID':>7} | {'Duration (ms)':>13} | "
          f"{'Wait (ms)':>10} | {'Priority':>8}")
    print(f"      {'-' * 54}")
    t = 0
    for rank, task in enumerate(schedule[:10], start=1):
        print(f"      {rank:>3} | {task['id']:>7} | {task['duration']:>13.2f} | "
              f"{t:>10.2f} | {task['priority']:>8}")
        t += task["duration"]

    # SJN ile FIFO yu karşılaştırdım
    fifo = fifo_schedule(tasks)
    print(f"\n    SJN vs FIFO comparison (n={n}):")
    print(f"      {'Metric':<16} | {'FIFO':>14} | {'SJN':>14} | {'Change':>8}")
    print(f"      {'-' * 61}")
    for key, label in [("avg_wait_time", "Avg Wait"),
                       ("avg_turnaround", "Avg Turnaround"),
                       ("max_turnaround", "Max Turnaround"),
                       ("total_makespan", "Makespan")]:
        f_val, s_val = fifo[key], metrics[key]
        change = (s_val - f_val) / f_val * 100 if f_val > 0 else 0
        print(f"      {label:<16} | {f_val:>14.2f} | {s_val:>14.2f} | {change:>+7.1f}%")

    return schedule, metrics

#benim yaptığım kısım bitişi

def fifo_schedule(tasks):
    """
    FIFO (İlk Giren İlk Çıkar) zamanlama metriklerini hesaplar.
    Görevler geliş sırasına (orijinal sıra) göre işlenir.

    HAZIR — DEĞİŞTİRMEYİN.
    """
    current_time = 0
    total_wait = 0
    total_turnaround = 0
    completion_times = []

    for task in tasks:
        wait_time = current_time
        turnaround = current_time + task["duration"]
        total_wait += wait_time
        total_turnaround += turnaround
        completion_times.append(turnaround)
        current_time = turnaround

    n = len(tasks)
    metrics = {
        "avg_wait_time": total_wait / n if n > 0 else 0,
        "avg_turnaround": total_turnaround / n if n > 0 else 0,
        "max_turnaround": max(completion_times) if completion_times else 0,
        "total_makespan": current_time,
    }

    return metrics


# ============================================================
# BÖLÜM 4: BENCHMARK (HAZIR — DEĞİŞTİRMEYİN)
# ============================================================

def benchmark_sorting(sort_func, name, sizes, data_generator, trials=5):
    """
    Bir sıralama fonksiyonunun çalışma süresini farklı girdi boyutlarında ölçer.

    Argümanlar:
        sort_func: ölçülecek fonksiyon
        name: ekranda gösterilecek ad
        sizes: girdi boyutlarının listesi
        data_generator: function(n) → list
        trials: her boyut için deneme sayısı
    Döndürür:
        boyut → medyan süre eşlemesini içeren sözlük
    """
    results = {}

    print(f"\n  {'='*60}")
    print(f"  Benchmarking: {name}")
    print(f"  {'='*60}")
    print(f"  {'n':>8} | {'Median (s)':>12} | {'Std Dev':>12} | {'T/n²':>12} | {'T/n·logn':>12}")
    print(f"  {'-' * 62}")

    for n in sizes:
        times = []
        for _ in range(trials):
            data = data_generator(n)
            start = time.perf_counter()
            sort_func(data)
            elapsed = time.perf_counter() - start
            times.append(elapsed)

        median = sorted(times)[len(times) // 2]
        std = (sum((t - median)**2 for t in times) / len(times)) ** 0.5

        ratio_n2 = median / (n * n) if n > 0 else 0
        ratio_nlogn = median / (n * math.log2(n)) if n > 1 else 0

        results[n] = median
        print(f"  {n:>8} | {median:>12.6f} | {std:>12.6f} | "
              f"{ratio_n2:>12.2e} | {ratio_nlogn:>12.2e}")

    return results


# Benchmark için veri üreteçleri
def random_data(n):
    """n boyutunda rastgele veri üretir."""
    return [random.randint(0, n * 10) for _ in range(n)]

def sorted_data(n):
    """n boyutunda zaten sıralı veri üretir."""
    return list(range(n))

def reverse_data(n):
    """n boyutunda ters sıralı veri üretir."""
    return list(range(n, 0, -1))


# ============================================================
# BÖLÜM 5: GÖRSELLEŞTİRME (TODO — BUNU SİZ TAMAMLAYACAKSINIZ)
# ============================================================

def create_benchmark_plots(results_dict, sizes):
    """
    Kapsamlı benchmark görselleştirmesi oluşturur.

    Argümanlar:
        results_dict: {"Algoritma Adı": {n: süre, ...}, ...}
        sizes: test edilen girdi boyutlarının listesi
    """
    if not HAS_MATPLOTLIB:
        print("\n  Skipping plots (matplotlib not installed).")
        return

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    colors = ['#e74c3c', '#3498db', '#2ecc71', '#9b59b6']

    # ----------------------------------------------------------
    # Grafik 1: Mutlak çalışma süresi (HAZIR)
    # ----------------------------------------------------------
    ax = axes[0][0]
    for i, (name, results) in enumerate(results_dict.items()):
        ns = sorted(results.keys())
        times = [results[n] for n in ns]
        ax.plot(ns, times, 'o-', color=colors[i % len(colors)],
                label=name, markersize=5)
    ax.set_xlabel('Input Size (n)')
    ax.set_ylabel('Time (seconds)')
    ax.set_title('Runtime Comparison')
    ax.legend()
    ax.grid(True, alpha=0.3)

    # ----------------------------------------------------------
    # Grafik 2: Log-log ölçek (HAZIR)
    # ----------------------------------------------------------
    ax = axes[0][1]
    for i, (name, results) in enumerate(results_dict.items()):
        ns = sorted(results.keys())
        times = [results[n] for n in ns]
        ax.loglog(ns, times, 'o-', color=colors[i % len(colors)],
                  label=name, markersize=5)
    ax.set_xlabel('Input Size (n)')
    ax.set_ylabel('Time (seconds)')
    ax.set_title('Log-Log Scale (slope ≈ complexity exponent)')
    ax.legend()
    ax.grid(True, alpha=0.3)

    # ----------------------------------------------------------
    # Grafik 3: Girdi dağılımına duyarlılık (HAZIR)
    # ----------------------------------------------------------
    ax = axes[1][0]
    test_sizes = [100, 500, 1000, 2000, 5000]
    for dist_name, gen in [("Random", random_data),
                           ("Sorted", sorted_data),
                           ("Reverse", reverse_data)]:
        times = []
        for n in test_sizes:
            data = gen(n)
            start = time.perf_counter()
            insertion_sort(data)
            times.append(time.perf_counter() - start)
        ax.plot(test_sizes, times, 'o-', label=dist_name, markersize=5)
    ax.set_xlabel('Input Size (n)')
    ax.set_ylabel('Time (seconds)')
    ax.set_title('Insertion Sort: Input Distribution Sensitivity')
    ax.legend()
    ax.grid(True, alpha=0.3)

    # ----------------------------------------------------------
    # Grafik 4: SJN ve FIFO zamanlama karşılaştırması (TODO)
    # ----------------------------------------------------------
    ax = axes[1][1]

    # ============================================================
    # TODO 5: SJN ve FIFO karşılaştırma grafiğini çizin (10 puan)
    #
    # Birkaç veri seti boyutu için (ör. [100, 500, 1000, 2000, 5000]):
    #   1. O boyutta bir iş yükü üretin
    #   2. fifo_schedule() ile FIFO metriklerini hesaplayın
    #   3. sjn_schedule() ile, merge_sort kullanarak SJN metriklerini hesaplayın
    #   4. Her iki politika için ortalama bekleme süresini çizin
    #
    # Örnek:
    #   ax.plot(sched_sizes, fifo_waits, 'o-', label='FIFO', ...)
    #   ax.plot(sched_sizes, sjn_waits, 'o-', label='SJN', ...)
    # ============================================================
    
    
#benim yaptığım kısım başlangıcı

    import io
    import contextlib

    sched_sizes = [100, 500, 1000, 2000, 5000]
    fifo_waits = []
    sjn_waits = []
    sched_file = "sched_workload.csv"  # ana cpu_workload.csv'nin ayrı tuttum
    for n in sched_sizes:
       
        #  "Generated/Loaded" satırları için
        with contextlib.redirect_stdout(io.StringIO()):
            generate_cpu_workload(n, filename=sched_file)
            workload = load_dataset(sched_file)

        # FIFO metrikleri
        fifo_waits.append(fifo_schedule(workload)["avg_wait_time"])

        # SJN metrikleri merge_sort ile
        with contextlib.redirect_stdout(io.StringIO()):
            _, sjn_m = sjn_schedule(workload, merge_sort)
        sjn_waits.append(sjn_m["avg_wait_time"])

    if os.path.exists(sched_file):
        os.remove(sched_file)  # geçici dosyayı sil

    # 4. Her iki ort bekleme süresi 
    ax.plot(sched_sizes, fifo_waits, 'o-', color=colors[0], label='FIFO', markersize=5)
    ax.plot(sched_sizes, sjn_waits, 's-', color=colors[2], label='SJN (merge sort)',
            markersize=5)
    for n, f_w, s_w in zip(sched_sizes, fifo_waits, sjn_waits):
        ax.annotate(f"-{(f_w - s_w) / f_w * 100:.0f}%", (n, s_w),
                    textcoords="offset points", xytext=(0, -14),
                    ha='center', fontsize=8, color=colors[2])
    ax.margins(y=0.1)  # alttaki yüzde etiketleri eksene taşmasın (bu kısımlar zor geldi anlamadım yapay zekadan destek aldım)

    print(f"  Scheduling comparison (avg wait, ms):")
    for n, f_w, s_w in zip(sched_sizes, fifo_waits, sjn_waits):
        print(f"    n={n:>5}: FIFO={f_w:>12.2f}  SJN={s_w:>12.2f}  "
              f"(-{(f_w - s_w) / f_w * 100:.1f}%)")

#benim yaptığım kısım bitişi


    ax.set_xlabel('Number of Tasks')
    ax.set_ylabel('Average Wait Time (ms)')
    ax.set_title('Scheduling Policy Comparison')
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.suptitle('Project 1: Sorting & Scheduling Analysis',
                 fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('project1_results.png', dpi=150, bbox_inches='tight')
    print("  Saved: project1_results.png")
    plt.close()
    
    

# ============================================================
# BÖLÜM 6: MAIN (HAZIR — DEĞİŞTİRMEYİN)
# ============================================================

def main():
    print("=" * 60)
    print("Project 1")
    print("Sorting and Scheduling in Real Workloads")
    print("=" * 60)

    # --- Adım 1: Veri setini üret ve yükle ---
    print("\n[1] Generating & loading dataset...")
    generate_cpu_workload(5000)
    tasks = load_dataset()
    durations = extract_durations(tasks)
    print(f"    Total tasks: {len(tasks)}")

    # --- Adım 2: Sıralama gerçeklemelerini doğrula ---
    print("\n[2] Verifying sorting implementations...")
    ins_ok = test_sorting(insertion_sort, "Insertion Sort")
    mrg_ok = test_sorting(merge_sort, "Merge Sort")

    if not (ins_ok and mrg_ok):
        print("\n  [!] Some sorting tests failed. Fix your implementations before proceeding!")
        print("  The benchmarks will still run, but results may be incorrect.\n")

    # --- Adım 3: SJN zamanlaması ---
    print("\n[3] SJN Scheduling Analysis...")
    print("  Using Insertion Sort:")
    sjn_sched_ins, sjn_metrics_ins = sjn_schedule(tasks, insertion_sort)
    fifo_metrics = fifo_schedule(tasks)

    print(f"\n  FIFO Scheduling Metrics:")
    print(f"    Avg Wait Time:   {fifo_metrics['avg_wait_time']:.2f} ms")
    print(f"    Avg Turnaround:  {fifo_metrics['avg_turnaround']:.2f} ms")
    print(f"    Max Turnaround:  {fifo_metrics['max_turnaround']:.2f} ms")
    print(f"    Total Makespan:  {fifo_metrics['total_makespan']:.2f} ms")

    print(f"\n  SJN Scheduling Metrics (Insertion Sort):")
    print(f"    Avg Wait Time:   {sjn_metrics_ins['avg_wait_time']:.2f} ms")
    print(f"    Avg Turnaround:  {sjn_metrics_ins['avg_turnaround']:.2f} ms")
    print(f"    Max Turnaround:  {sjn_metrics_ins['max_turnaround']:.2f} ms")
    print(f"    Total Makespan:  {sjn_metrics_ins['total_makespan']:.2f} ms")

    if fifo_metrics['avg_wait_time'] > 0:
        improvement = ((fifo_metrics['avg_wait_time'] - sjn_metrics_ins['avg_wait_time'])
                       / fifo_metrics['avg_wait_time'] * 100)
        print(f"\n  SJN reduces average wait time by {improvement:.1f}% compared to FIFO!")

    # --- Adım 4: Benchmark'ları çalıştır ---
    print("\n[4] Running benchmarks...")
    sizes_small = [100, 500, 1000, 2000, 5000]
    sizes_large = [100, 500, 1000, 5000, 10000, 50000]

    results_ins = benchmark_sorting(insertion_sort, "Insertion Sort",
                                    sizes_small, random_data)
    results_merge = benchmark_sorting(merge_sort, "Merge Sort",
                                      sizes_large, random_data)
    results_builtin = benchmark_sorting(sorted, "Python sorted()",
                                        sizes_large, random_data)

    # --- Adım 5: Grafikleri üret ---
    print("\n[5] Generating plots...")
    all_results = {
        "Insertion Sort": results_ins,
        "Merge Sort": results_merge,
        "Python sorted()": results_builtin,
    }
    # Ana karşılaştırma için ortak boyutları kullan
    common_sizes = sorted(set(results_ins.keys()) & set(results_merge.keys()))
    create_benchmark_plots(all_results, common_sizes)

    # --- Adım 6: Özet ---
    print("\n[6] Summary...")
    print("  " + "=" * 55)
    print("  Compare Insertion Sort vs Merge Sort (common sizes):")
    print(f"  {'n':>8} | {'Insertion (s)':>14} | {'Merge (s)':>14} | {'Ratio':>8}")
    print(f"  {'-' * 52}")
    for n in common_sizes:
        if n in results_ins and n in results_merge:
            ins_t = results_ins[n]
            mrg_t = results_merge[n]
            ratio = ins_t / mrg_t if mrg_t > 0 else float('inf')
            print(f"  {n:>8} | {ins_t:>14.6f} | {mrg_t:>14.6f} | {ratio:>8.2f}x")
    print("  " + "=" * 55)

    print("\n" + "=" * 60)
    print("Experiment complete! Check project1_results.png for plots.")
    print("Use these results for your project report.")
    print("=" * 60)


if __name__ == "__main__":
    main()
