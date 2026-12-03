html_content = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DT(eBook) - Productivity Tracker</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    body { font-family: 'Inter', sans-serif; background-color: #f1f5f9; color: #0f172a; }
    .tab-active { border-bottom: 2px solid #2563eb; color: #2563eb; font-weight: 600; }
    .badge-occupied { background-color: #dbeafe; color: #1e40af; }
    .badge-idle { background-color: #dcfce7; color: #166534; }
    .badge-inprogress { background-color: #fef3c7; color: #92400e; }
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- ==================== LOGIN SCREEN ==================== -->
  <div id="loginScreen" class="min-h-screen flex items-center justify-center p-4 bg-gradient-to-br from-slate-900 via-blue-950 to-slate-900">
    <div class="bg-white rounded-2xl shadow-2xl max-w-4xl w-full grid md:grid-cols-2 overflow-hidden">
      <!-- Left Info Panel -->
      <div class="p-8 bg-slate-900 text-white flex flex-col justify-between">
        <div>
          <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-500/20 text-blue-300 text-xs font-semibold mb-4">
            <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            Digital Publishing Production
          </div>
          <h1 class="text-2xl font-bold tracking-tight mb-2">DT(eBook) - Productivity Tracker</h1>
          <p class="text-slate-400 text-sm leading-relaxed">
            Track resource occupancy (7-member team + Lead), select Project ID&amp; Name, Ebook_ISBN, Title Name, Stage &amp; Task from built-in inventory, log Start &amp; End Time, and export Daily, Weekly &amp; Monthly reports.
          </p>
        </div>

        <div class="mt-8">
          <p class="text-xs uppercase tracking-wider text-slate-400 font-semibold mb-3">1-Click Quick Login (Team Lead &amp; 7 Resources)</p>
          <div class="grid grid-cols-2 gap-2 text-xs">
            <button type="button" onclick="quickLogin('ADMIN')" class="p-2.5 rounded-lg bg-blue-600/20 hover:bg-blue-600/40 border border-blue-500/30 text-left transition">
              <div class="font-bold text-blue-300">Mathiyazhagan</div>
              <div class="text-slate-400 text-[11px]">Team Lead (ADMIN)</div>
            </button>
            <button type="button" onclick="quickLogin('SRIDHARSHAN')" class="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-left transition">
              <div class="font-semibold text-white">Sridharshan</div>
              <div class="text-slate-400 text-[11px]">Resource 1</div>
            </button>
            <button type="button" onclick="quickLogin('NUSRATH')" class="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-left transition">
              <div class="font-semibold text-white">Nusrath</div>
              <div class="text-slate-400 text-[11px]">Resource 2</div>
            </button>
            <button type="button" onclick="quickLogin('SHARMILA')" class="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-left transition">
              <div class="font-semibold text-white">Sharmila</div>
              <div class="text-slate-400 text-[11px]">Resource 3</div>
            </button>
            <button type="button" onclick="quickLogin('RASIGA')" class="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-left transition">
              <div class="font-semibold text-white">Rasiga</div>
              <div class="text-slate-400 text-[11px]">Resource 4</div>
            </button>
            <button type="button" onclick="quickLogin('SUGUNA')" class="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-left transition">
              <div class="font-semibold text-white">Suguna</div>
              <div class="text-slate-400 text-[11px]">Resource 5</div>
            </button>
            <button type="button" onclick="quickLogin('DIVYA')" class="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-left transition">
              <div class="font-semibold text-white">Divya</div>
              <div class="text-slate-400 text-[11px]">Resource 6</div>
            </button>
            <button type="button" onclick="quickLogin('DELITH')" class="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-left transition">
              <div class="font-semibold text-white">Delith</div>
              <div class="text-slate-400 text-[11px]">Resource 7</div>
            </button>
          </div>
        </div>
      </div>

      <!-- Right Form Panel -->
      <div class="p-8 flex flex-col justify-center">
        <h2 class="text-xl font-bold text-slate-800 mb-1">Team Sign In</h2>
        <p class="text-sm text-slate-500 mb-6">Enter your Assignee Name &amp; PIN (Default PIN: <code class="bg-slate-100 px-1.5 py-0.5 rounded font-semibold">1234</code>)</p>

        <form id="loginForm" onsubmit="handleLogin(event)" class="space-y-4">
          <div>
            <label class="block text-xs font-semibold uppercase text-slate-600 mb-1">Assignee Name / ID</label>
            <input type="text" id="loginUser" placeholder="e.g., Mathiyazhagan or Sridharshan" required
              class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none text-sm" />
          </div>
          <div>
            <label class="block text-xs font-semibold uppercase text-slate-600 mb-1">Password / PIN</label>
            <input type="password" id="loginPass" placeholder="••••" required
              class="w-full px-3.5 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none text-sm" />
          </div>
          <div id="loginError" class="hidden text-xs text-red-600 bg-red-50 p-2.5 rounded-lg border border-red-200"></div>
          <button type="submit" class="w-full py-2.5 px-4 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg shadow transition text-sm">
            Sign In to Workspace
          </button>
        </form>

        <div class="mt-6 pt-5 border-t border-slate-200 text-xs text-slate-500 flex items-center justify-between">
          <span>Mode: <strong class="text-slate-700">GitHub Live + CSV Sync</strong></span>
          <button type="button" onclick="resetDemoData()" class="text-blue-600 hover:underline">Reset Sample Data</button>
        </div>
      </div>
    </div>
  </div>

  <!-- ==================== MAIN APP SHELL ==================== -->
  <div id="appShell" class="hidden min-h-screen flex flex-col">
    <!-- Top Navbar -->
    <header class="bg-white border-b border-slate-200 sticky top-0 z-30">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="w-9 h-9 rounded-lg bg-blue-600 text-white flex items-center justify-center font-bold text-sm">DT</div>
          <div>
            <div class="font-bold text-slate-900 leading-tight">DT(eBook) - Productivity Tracker</div>
            <div class="text-xs text-slate-500 flex items-center gap-2">
              <span id="liveClock">--:--:--</span>
              <span>•</span>
              <span class="text-emerald-600 font-medium">● Active</span>
            </div>
          </div>
        </div>

        <!-- Navigation Tabs -->
        <nav class="hidden md:flex items-center gap-6 h-full">
          <button type="button" onclick="switchTab('workspace')" id="tabBtn-workspace" class="tab-active h-full px-1 text-sm flex items-center gap-2">
            Task Workspace
          </button>
          <button type="button" onclick="switchTab('inventory')" id="tabBtn-inventory" class="text-slate-600 hover:text-slate-900 h-full px-1 text-sm flex items-center gap-2">
            Inventory Sheet
          </button>
          <button type="button" onclick="switchTab('reports')" id="tabBtn-reports" class="text-slate-600 hover:text-slate-900 h-full px-1 text-sm flex items-center gap-2">
            Productivity Reports
          </button>
        </nav>

        <!-- User Profile & Logout -->
        <div class="flex items-center gap-3">
          <div class="text-right hidden sm:block">
            <div id="currentUserName" class="text-sm font-semibold text-slate-800">User</div>
            <div id="currentUserRole" class="text-xs text-slate-500">Role</div>
          </div>
          <button type="button" onclick="logout()" class="px-3 py-1.5 text-xs font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 rounded-lg transition">
            Logout
          </button>
        </div>
      </div>

      <!-- Mobile Tabs -->
      <div class="md:hidden flex border-t border-slate-200 bg-slate-50">
        <button type="button" onclick="switchTab('workspace')" class="flex-1 py-2.5 text-xs font-semibold text-center border-r">Workspace</button>
        <button type="button" onclick="switchTab('inventory')" class="flex-1 py-2.5 text-xs font-semibold text-center border-r">Inventory</button>
        <button type="button" onclick="switchTab('reports')" class="flex-1 py-2.5 text-xs font-semibold text-center">Reports</button>
      </div>
    </header>

    <!-- Main Content Container -->
    <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6">

      <!-- ==================== TAB 1: TASK WORKSPACE ==================== -->
      <section id="tab-workspace" class="space-y-6">
        <!-- Top KPI Cards (7 Resources Occupancy) -->
        <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
          <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
            <div class="text-xs font-semibold text-slate-500 uppercase">Production Team</div>
            <div class="mt-1 flex items-baseline justify-between">
              <div class="text-2xl font-bold text-slate-900">7</div>
              <span class="text-xs text-slate-500">Resources (+ Lead)</span>
            </div>
          </div>
          <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
            <div class="text-xs font-semibold text-blue-600 uppercase">Occupied Resources</div>
            <div class="mt-1 flex items-baseline justify-between">
              <div id="kpiOccupied" class="text-2xl font-bold text-blue-700">0</div>
              <span id="kpiOccupiedPct" class="text-xs font-medium px-2 py-0.5 rounded-full badge-occupied">0% Active</span>
            </div>
          </div>
          <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
            <div class="text-xs font-semibold text-emerald-600 uppercase">Idle / Free Resources</div>
            <div class="mt-1 flex items-baseline justify-between">
              <div id="kpiIdle" class="text-2xl font-bold text-emerald-700">7</div>
              <span class="text-xs font-medium px-2 py-0.5 rounded-full badge-idle">Available</span>
            </div>
          </div>
          <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
            <div class="text-xs font-semibold text-slate-500 uppercase">Today's Completed Tasks</div>
            <div class="mt-1 flex items-baseline justify-between">
              <div id="kpiTodayCompleted" class="text-2xl font-bold text-slate-900">0</div>
              <span id="kpiTodayPages" class="text-xs text-slate-500">0 UOM</span>
            </div>
          </div>
        </div>

        <!-- Full-Width Horizontal Task Console -->
        <div class="bg-white p-6 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex items-center justify-between mb-4">
            <div>
              <h3 class="text-base font-bold text-slate-900">Start / Complete Task</h3>
              <p class="text-xs text-slate-500">Select Assignee, Project ID&amp; Name, Ebook_ISBN, Title Name, Stage &amp; Task horizontally</p>
            </div>
            <span id="activeTaskBadge" class="hidden px-3 py-1 rounded-full text-xs font-semibold bg-amber-100 text-amber-800 animate-pulse">
              ● Task Running
            </span>
          </div>

          <!-- Horizontal Row 1: Assignee | 1. Project ID& Name | 2. Ebook_ISBN -->
          <div class="grid md:grid-cols-12 gap-4 mb-4">
            <div class="md:col-span-3">
              <label class="block text-xs font-semibold text-slate-600 mb-1">Assignee</label>
              <select id="taskResourceSelect" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm bg-slate-50 font-medium"></select>
            </div>
            <div class="md:col-span-5">
              <label class="block text-xs font-semibold text-slate-600 mb-1">1. Project ID&amp; Name</label>
              <select id="selProject" onchange="onProjectChange()" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:ring-2 focus:ring-blue-500 outline-none">
                <option value="">-- Choose Project ID&amp; Name --</option>
              </select>
            </div>
            <div class="md:col-span-4">
              <label class="block text-xs font-semibold text-slate-600 mb-1">2. Ebook_ISBN</label>
              <select id="selIsbn" onchange="onIsbnChange()" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:ring-2 focus:ring-blue-500 outline-none">
                <option value="">-- Choose Ebook_ISBN --</option>
              </select>
            </div>
          </div>

          <!-- Horizontal Row 2: 3. Title Name | 4. Stage | 5. Task -->
          <div id="selectionRow2" class="grid md:grid-cols-12 gap-4 mb-4">
            <div class="md:col-span-6">
              <label class="block text-xs font-semibold text-slate-600 mb-1">3. Title Name</label>
              <select id="selTitleItem" onchange="onTitleItemChange()" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:ring-2 focus:ring-blue-500 outline-none">
                <option value="">-- Choose Title Name --</option>
              </select>
            </div>
            <div class="md:col-span-3">
              <label class="block text-xs font-semibold text-slate-600 mb-1">4. Stage</label>
              <select id="selStage" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:ring-2 focus:ring-blue-500 outline-none"></select>
            </div>
            <div class="md:col-span-3">
              <label class="block text-xs font-semibold text-slate-600 mb-1">5. Task</label>
              <select id="selTaskType" class="w-full px-3 py-2 rounded-lg border border-slate-300 text-sm focus:ring-2 focus:ring-blue-500 outline-none"></select>
            </div>
          </div>

          <!-- Horizontal Row 3: Selected File Metadata + Start Button side-by-side -->
          <div id="startActionRow" class="flex flex-wrap items-center justify-between gap-4 pt-2 border-t border-slate-100">
            <div id="selectedFileCard" class="hidden flex-1 flex flex-wrap items-center gap-6 px-4 py-2.5 rounded-xl bg-slate-50 border border-slate-200 text-xs">
              <div><span class="text-slate-500">Type:</span> <strong id="infoType" class="text-slate-900">-</strong></div>
              <div><span class="text-slate-500">Total UOM:</span> <strong id="infoTotalUom" class="text-blue-700">-</strong></div>
              <div><span class="text-slate-500">Due Date:</span> <strong id="infoDueDate" class="text-slate-900">-</strong></div>
              <div><span class="text-slate-500">1-Shift Target:</span> <strong id="infoTarget" class="text-slate-900">-</strong></div>
            </div>
            <div id="selectedFilePlaceholder" class="text-xs text-slate-400">Select Project, Ebook_ISBN &amp; Title Name above to enable Start button.</div>
            <button type="button" id="btnStartTask" onclick="startTask()" disabled
              class="px-6 py-2.5 bg-blue-600 disabled:bg-slate-300 disabled:cursor-not-allowed hover:bg-blue-700 text-white font-semibold rounded-lg shadow text-sm transition whitespace-nowrap">
              ▶ Start Task &amp; Log Start Time
            </button>
          </div>

          <!-- Active Running Task Box (Shown when selected Assignee has active task) -->
          <div id="runningTaskBox" class="hidden p-5 rounded-xl bg-blue-50 border border-blue-200 mt-4">
            <div class="flex flex-wrap items-center justify-between gap-4 mb-3">
              <div>
                <div class="text-xs font-semibold text-blue-700 uppercase">Currently Processing</div>
                <div id="runTitle" class="font-bold text-slate-900 text-sm">-</div>
                <div id="runMeta" class="text-xs text-slate-600 mt-0.5">Start Time: --:--</div>
              </div>
              <div class="text-right">
                <div class="text-xs text-slate-500">Elapsed Time</div>
                <div id="liveTimerDisplay" class="text-2xl font-mono font-bold text-blue-700">00:00:00</div>
              </div>
            </div>

            <div class="grid sm:grid-cols-12 gap-3 pt-3 border-t border-blue-200/80 items-end">
              <div class="sm:col-span-3">
                <label class="block text-xs font-semibold text-slate-700 mb-1">Completed UOM</label>
                <input type="number" id="completedUnitsInput" min="1" class="w-full px-3 py-2 rounded-lg border border-blue-300 bg-white text-sm font-bold" />
              </div>
              <div class="sm:col-span-6">
                <label class="block text-xs font-semibold text-slate-700 mb-1">Remarks (Optional)</label>
                <input type="text" id="completedRemarksInput" placeholder="e.g., QA passed" class="w-full px-3 py-2 rounded-lg border border-blue-300 bg-white text-sm" />
              </div>
              <div class="sm:col-span-3">
                <button type="button" onclick="completeActiveTask()" class="w-full py-2 px-4 bg-emerald-600 hover:bg-emerald-700 text-white font-semibold rounded-lg shadow text-sm transition">
                  ✓ Complete Task
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- ==================== BOTTOM SECTION: LIVE TEAM OCCUPANCY (OCCUPIED VS IDLE) ==================== -->
        <div class="bg-white p-6 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex items-center justify-between mb-4">
            <div>
              <h3 class="text-base font-bold text-slate-900">Live Team Occupancy (Occupied vs Idle)</h3>
              <p class="text-xs text-slate-500">Real-time status of all assignees across the production team</p>
            </div>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-slate-100 text-slate-700 font-bold border-y border-slate-300">
                  <th class="py-2.5 px-3">Assignee</th>
                  <th class="py-2.5 px-3">Role</th>
                  <th class="py-2.5 px-3 text-center">Status</th>
                  <th class="py-2.5 px-3">Project ID&amp; Name</th>
                  <th class="py-2.5 px-3">Ebook_ISBN</th>
                  <th class="py-2.5 px-3">Title Name</th>
                  <th class="py-2.5 px-3">Stage</th>
                  <th class="py-2.5 px-3">Task</th>
                  <th class="py-2.5 px-3">Start Time</th>
                  <th class="py-2.5 px-3 text-right">Live Timer</th>
                </tr>
              </thead>
              <tbody id="teamOccupancyTableBody" class="divide-y divide-slate-200"></tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- ==================== TAB 2: INVENTORY SHEET ==================== -->
      <section id="tab-inventory" class="hidden space-y-6">
        <div class="bg-white p-6 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-4 mb-6">
            <div>
              <h2 class="text-lg font-bold text-slate-900">Production Inventory Sheet</h2>
              <p class="text-xs text-slate-500">Columns: Project ID&amp; Name, Ebook_ISBN, Title Name, Type, Total UOM, Stage, Task, Due Date, Assignee, Start Time, End Time</p>
            </div>
            <div class="flex flex-wrap items-center gap-2">
              <button type="button" onclick="downloadInventoryTemplate()" class="px-3 py-2 text-xs font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 rounded-lg border border-slate-300">
                ↓ Sample CSV Template
              </button>
              <label class="px-3 py-2 text-xs font-semibold text-white bg-emerald-600 hover:bg-emerald-700 rounded-lg cursor-pointer shadow-sm">
                ↑ Import Inventory CSV
                <input type="file" id="csvUploadInput" accept=".csv" onchange="handleCsvUpload(event)" class="hidden" />
              </label>
              <button type="button" onclick="toggleAddModal(true)" class="px-3 py-2 text-xs font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-lg shadow-sm">
                + Add Title Row
              </button>
            </div>
          </div>

          <!-- Filter Bar -->
          <div class="grid sm:grid-cols-4 gap-3 mb-4">
            <input type="text" id="invSearch" onkeyup="renderInventoryTable()" placeholder="Search Project, ISBN, Title..."
              class="px-3 py-2 rounded-lg border border-slate-300 text-xs" />
            <select id="invProjectFilter" onchange="renderInventoryTable()" class="px-3 py-2 rounded-lg border border-slate-300 text-xs">
              <option value="ALL">All Projects</option>
            </select>
            <select id="invStageFilter" onchange="renderInventoryTable()" class="px-3 py-2 rounded-lg border border-slate-300 text-xs">
              <option value="ALL">All Stages</option>
            </select>
            <select id="invStatusFilter" onchange="renderInventoryTable()" class="px-3 py-2 rounded-lg border border-slate-300 text-xs">
              <option value="ALL">All Statuses</option>
              <option value="Pending">Pending</option>
              <option value="In Progress">In Progress</option>
              <option value="Completed">Completed</option>
            </select>
          </div>

          <!-- Inventory Table with Exact Sheet Headers -->
          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-slate-100 text-slate-700 font-bold border-y border-slate-300">
                  <th class="py-2.5 px-2.5">Project ID&amp; Name</th>
                  <th class="py-2.5 px-2.5">Ebook_ISBN</th>
                  <th class="py-2.5 px-2.5">Title Name</th>
                  <th class="py-2.5 px-2.5">Type</th>
                  <th class="py-2.5 px-2.5 text-right">Total UOM</th>
                  <th class="py-2.5 px-2.5">Stage</th>
                  <th class="py-2.5 px-2.5">Task</th>
                  <th class="py-2.5 px-2.5">Due Date</th>
                  <th class="py-2.5 px-2.5">Assignee</th>
                  <th class="py-2.5 px-2.5">Start Time</th>
                  <th class="py-2.5 px-2.5">End Time</th>
                  <th class="py-2.5 px-2.5 text-right">Action</th>
                </tr>
              </thead>
              <tbody id="inventoryTableBody" class="divide-y divide-slate-200"></tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- ==================== TAB 3: PRODUCTIVITY REPORTS ==================== -->
      <section id="tab-reports" class="hidden space-y-6">
        <div class="bg-white p-6 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-4 mb-6">
            <div>
              <h2 class="text-lg font-bold text-slate-900">Assignee Productivity Report (Daily / Weekly / Monthly)</h2>
              <p class="text-xs text-slate-500">Efficiency % = (Actual UOM / Expected UOM for Hours Worked) &times; 100</p>
            </div>

            <div class="flex flex-wrap items-center gap-2">
              <div class="inline-flex rounded-lg bg-slate-100 p-1 border border-slate-200">
                <button type="button" onclick="setReportPeriod('daily')" id="repBtn-daily" class="px-3 py-1.5 text-xs font-semibold rounded-md bg-white text-blue-600 shadow-sm">Daily</button>
                <button type="button" onclick="setReportPeriod('weekly')" id="repBtn-weekly" class="px-3 py-1.5 text-xs font-semibold rounded-md text-slate-600">Weekly</button>
                <button type="button" onclick="setReportPeriod('monthly')" id="repBtn-monthly" class="px-3 py-1.5 text-xs font-semibold rounded-md text-slate-600">Monthly</button>
              </div>

              <select id="repResourceFilter" onchange="renderReports()" class="px-3 py-2 rounded-lg border border-slate-300 text-xs font-medium">
                <option value="ALL">All Assignees</option>
              </select>

              <button type="button" onclick="exportReportCsv()" class="px-3.5 py-2 text-xs font-semibold text-white bg-emerald-600 hover:bg-emerald-700 rounded-lg shadow-sm">
                ↓ Export Report (CSV / Excel)
              </button>
            </div>
          </div>

          <!-- Report Summary Cards -->
          <div class="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs text-slate-500 font-semibold uppercase">Tasks Completed</div>
              <div id="repTotalTasks" class="text-2xl font-bold text-slate-900 mt-1">0</div>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs text-slate-500 font-semibold uppercase">Total Pages UOM</div>
              <div id="repTotalPages" class="text-2xl font-bold text-blue-700 mt-1">0</div>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs text-slate-500 font-semibold uppercase">Other UOM (Assets/Chapters/etc.)</div>
              <div id="repTotalAssets" class="text-2xl font-bold text-indigo-700 mt-1">0</div>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs text-slate-500 font-semibold uppercase">Avg Team Productivity</div>
              <div id="repAvgEff" class="text-2xl font-bold text-emerald-700 mt-1">0%</div>
            </div>
          </div>

          <!-- Chart + Resource Summary Table -->
          <div class="grid lg:grid-cols-12 gap-6 mb-6">
            <div class="lg:col-span-5 p-4 rounded-xl border border-slate-200 bg-white">
              <h3 class="text-xs font-bold uppercase text-slate-600 mb-3">Assignee-Wise Productivity %</h3>
              <canvas id="productivityChart" height="220"></canvas>
            </div>
            <div class="lg:col-span-7 p-4 rounded-xl border border-slate-200 bg-white overflow-x-auto">
              <h3 class="text-xs font-bold uppercase text-slate-600 mb-3">Assignee Summary Scorecard</h3>
              <table class="w-full text-left border-collapse text-xs">
                <thead>
                  <tr class="border-b border-slate-200 text-slate-500 uppercase">
                    <th class="py-2 pr-2">Assignee</th>
                    <th class="py-2 px-2 text-center">Tasks</th>
                    <th class="py-2 px-2 text-right">Pages UOM</th>
                    <th class="py-2 px-2 text-right">Other UOM</th>
                    <th class="py-2 px-2 text-right">Hours</th>
                    <th class="py-2 pl-2 text-right">Efficiency %</th>
                  </tr>
                </thead>
                <tbody id="resourceScorecardBody" class="divide-y divide-slate-100"></tbody>
              </table>
            </div>
          </div>

          <!-- Detailed Timestamp Audit Log -->
          <div>
            <h3 class="text-xs font-bold uppercase text-slate-600 mb-3">Detailed Task Start / End Audit Log</h3>
            <div class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-xs">
                <thead>
                  <tr class="bg-slate-100 text-slate-700 font-bold border-y border-slate-300">
                    <th class="py-2 px-2.5">Project ID&amp; Name</th>
                    <th class="py-2 px-2.5">Ebook_ISBN</th>
                    <th class="py-2 px-2.5">Title Name</th>
                    <th class="py-2 px-2.5">Type</th>
                    <th class="py-2 px-2.5 text-right">Total UOM</th>
                    <th class="py-2 px-2.5">Stage</th>
                    <th class="py-2 px-2.5">Task</th>
                    <th class="py-2 px-2.5">Due Date</th>
                    <th class="py-2 px-2.5">Assignee</th>
                    <th class="py-2 px-2.5">Start Time</th>
                    <th class="py-2 px-2.5">End Time</th>
                    <th class="py-2 px-2.5 text-right">Efficiency</th>
                  </tr>
                </thead>
                <tbody id="detailedLogBody" class="divide-y divide-slate-200"></tbody>
              </table>
            </div>
          </div>
        </div>
      </section>
    </main>
  </div>

  <!-- ==================== ADD INVENTORY ITEM MODAL ==================== -->
  <div id="addInvModal" class="hidden fixed inset-0 bg-slate-900/60 z-50 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-lg w-full p-6 shadow-2xl">
      <div class="flex items-center justify-between mb-4">
        <h3 class="text-base font-bold text-slate-900">Add Production Inventory Row</h3>
        <button type="button" onclick="toggleAddModal(false)" class="text-slate-400 hover:text-slate-700 text-lg font-bold">&times;</button>
      </div>
      <form onsubmit="handleAddInventory(event)" class="space-y-3 text-xs">
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block font-semibold text-slate-700 mb-1">Project ID&amp; Name</label>
            <input type="text" id="newInvProject" list="projectSuggestions" placeholder="e.g., Scholastic_Magazine_26_27" required class="w-full px-3 py-2 rounded-lg border border-slate-300" />
            <datalist id="projectSuggestions">
              <option value="Scholastic_Magazine_26_27">
              <option value="BH365_50Stars_Reading_Order">
              <option value="IWB_Prime_Scholastic_2026">
              <option value="Haremi_FL_ePub_WCAG_2024">
              <option value="New Literacy DL CA28 GK-5 FPL Project">
              <option value="OUP_Phase8_2026-2027">
            </datalist>
          </div>
          <div>
            <label class="block font-semibold text-slate-700 mb-1">Ebook_ISBN</label>
            <input type="text" id="newInvIsbn" placeholder="978-1-338-84901-1" required class="w-full px-3 py-2 rounded-lg border border-slate-300" />
          </div>
        </div>
        <div>
          <label class="block font-semibold text-slate-700 mb-1">Title Name</label>
          <input type="text" id="newInvTitle" placeholder="e.g., Scholastic Science World - Ch 01" required class="w-full px-3 py-2 rounded-lg border border-slate-300" />
        </div>
        <div class="grid grid-cols-3 gap-3">
          <div>
            <label class="block font-semibold text-slate-700 mb-1">Type</label>
            <select id="newInvType" class="w-full px-3 py-2 rounded-lg border border-slate-300"></select>
          </div>
          <div>
            <label class="block font-semibold text-slate-700 mb-1">Total UOM</label>
            <input type="number" id="newInvUom" min="1" value="24" required class="w-full px-3 py-2 rounded-lg border border-slate-300" />
          </div>
          <div>
            <label class="block font-semibold text-slate-700 mb-1">1-Shift Target</label>
            <input type="number" id="newInvTarget" min="1" value="100" required class="w-full px-3 py-2 rounded-lg border border-slate-300" />
          </div>
        </div>
        <div class="grid grid-cols-3 gap-3">
          <div>
            <label class="block font-semibold text-slate-700 mb-1">Stage</label>
            <select id="newInvStage" class="w-full px-3 py-2 rounded-lg border border-slate-300"></select>
          </div>
          <div>
            <label class="block font-semibold text-slate-700 mb-1">Task</label>
            <select id="newInvTask" class="w-full px-3 py-2 rounded-lg border border-slate-300"></select>
          </div>
          <div>
            <label class="block font-semibold text-slate-700 mb-1">Due Date</label>
            <input type="date" id="newInvDueDate" required class="w-full px-3 py-2 rounded-lg border border-slate-300" />
          </div>
        </div>
        <div>
          <label class="block font-semibold text-slate-700 mb-1">Pre-Assign To (Optional)</label>
          <select id="newInvAssignee" class="w-full px-3 py-2 rounded-lg border border-slate-300"></select>
        </div>
        <div class="pt-3 flex justify-end gap-2">
          <button type="button" onclick="toggleAddModal(false)" class="px-4 py-2 rounded-lg border border-slate-300 text-slate-600 font-semibold">Cancel</button>
          <button type="submit" class="px-4 py-2 rounded-lg bg-blue-600 text-white font-semibold hover:bg-blue-700">Save to Inventory</button>
        </div>
      </form>
    </div>
  </div>

  <!-- ==================== CORE APPLICATION LOGIC ==================== -->
  <script>
    const TYPE_OPTIONS = [
      "Pages", "Slides", "Chapters", "Questions", "Assets - Audio/Video",
      "Assets - Audio", "Assets - Video", "Assets - Spreadsheets", "Corrections", "Activities"
    ];

    const STAGE_OPTIONS = ["Alpha", "Beta", "Gold", "Alpha Update"];

    const TASK_OPTIONS = [
      "Pagination", "TOC(content & Navigation)", "Image Popup", "Content",
      "Audio", "Video", "Reading Order", "Audio Sync", "Accessibility(NVDA)", "CCA", "Alt Text"
    ];

    const ASSIGNEE_LIST = [
      "Mathiyazhagan", "Sridharshan", "Nusrath", "Sharmila",
      "Rasiga", "Suguna", "Divya", "Delith"
    ];

    const USERS = {
      "ADMIN": { key: "ADMIN", name: "Mathiyazhagan", role: "Team Lead", pin: "1234" },
      "MATHIYAZHAGAN": { key: "ADMIN", name: "Mathiyazhagan", role: "Team Lead", pin: "1234" },
      "SRIDHARSHAN": { key: "SRIDHARSHAN", name: "Sridharshan", role: "Resource 1", pin: "1234" },
      "NUSRATH": { key: "NUSRATH", name: "Nusrath", role: "Resource 2", pin: "1234" },
      "SHARMILA": { key: "SHARMILA", name: "Sharmila", role: "Resource 3", pin: "1234" },
      "RASIGA": { key: "RASIGA", name: "Rasiga", role: "Resource 4", pin: "1234" },
      "SUGUNA": { key: "SUGUNA", name: "Suguna", role: "Resource 5", pin: "1234" },
      "DIVYA": { key: "DIVYA", name: "Divya", role: "Resource 6", pin: "1234" },
      "DELITH": { key: "DELITH", name: "Delith", role: "Resource 7", pin: "1234" }
    };

    const PRODUCTION_TEAM = [
      "Sridharshan", "Nusrath", "Sharmila", "Rasiga", "Suguna", "Divya", "Delith"
    ];

    const PROJECT_BENCHMARKS = {
      "Scholastic_Magazine_26_27": 100,
      "BH365_50Stars_Reading_Order": 350,
      "IWB_Prime_Scholastic_2026": 100,
      "Haremi_FL_ePub_WCAG_2024": 80,
      "New Literacy DL CA28 GK-5 FPL Project": 1000,
      "OUP_Phase8_2026-2027": 100
    };

    const DEFAULT_INVENTORY = [
      { id: "INV-01", project: "Scholastic_Magazine_26_27", isbn: "978-1-338-90101", title: "Scholastic Scope Nov - Full Issue", type: "Pages", uom: 24, stage: "Alpha", task: "Pagination", dueDate: "2026-12-04", assignee: "", startTime: "", endTime: "", target: 100, status: "Pending" },
      { id: "INV-02", project: "Scholastic_Magazine_26_27", isbn: "978-1-338-90102", title: "Scholastic Action Dec - Feature Articles", type: "Pages", uom: 24, stage: "Alpha", task: "Content", dueDate: "2026-12-04", assignee: "", startTime: "", endTime: "", target: 100, status: "Pending" },
      { id: "INV-03", project: "BH365_50Stars_Reading_Order", isbn: "978-0-544-77210", title: "BH365 50 Stars Anthology - Part 1", type: "Pages", uom: 420, stage: "Beta", task: "Reading Order", dueDate: "2026-12-03", assignee: "", startTime: "", endTime: "", target: 350, status: "Pending" },
      { id: "INV-04", project: "BH365_50Stars_Reading_Order", isbn: "978-0-544-77210", title: "BH365 50 Stars Anthology - Part 2", type: "Pages", uom: 420, stage: "Beta", task: "Reading Order", dueDate: "2026-12-04", assignee: "", startTime: "", endTime: "", target: 350, status: "Pending" },
      { id: "INV-05", project: "IWB_Prime_Scholastic_2026", isbn: "978-9-814-88201", title: "Prime Mathematics Grade 4 - Unit 1-4", type: "Pages", uom: 198, stage: "Alpha", task: "TOC(content & Navigation)", dueDate: "2026-12-04", assignee: "", startTime: "", endTime: "", target: 100, status: "Pending" },
      { id: "INV-06", project: "Haremi_FL_ePub_WCAG_2024", isbn: "978-1-789-44112", title: "Florida Science Grade 6 WCAG - Ch 1-3", type: "Pages", uom: 208, stage: "Gold", task: "Accessibility(NVDA)", dueDate: "2026-12-04", assignee: "", startTime: "", endTime: "", target: 80, status: "Pending" },
      { id: "INV-07", project: "Haremi_FL_ePub_WCAG_2024", isbn: "978-1-789-44113", title: "Florida History Grade 7 WCAG - Ch 4-6", type: "Pages", uom: 248, stage: "Gold", task: "Alt Text", dueDate: "2026-12-05", assignee: "", startTime: "", endTime: "", target: 80, status: "Pending" },
      { id: "INV-08", project: "New Literacy DL CA28 GK-5 FPL Project", isbn: "978-1-642-33001", title: "CA28 GK-5 Literacy Reader A", type: "Pages", uom: 1000, stage: "Alpha", task: "Pagination", dueDate: "2026-12-05", assignee: "", startTime: "", endTime: "", target: 1000, status: "Pending" },
      { id: "INV-09", project: "OUP_Phase8_2026-2027", isbn: "OUP-P8-BATCH-01", title: "OUP Digital Assessment Audio/Video Pack", type: "Assets - Audio/Video", uom: 3, stage: "Alpha Update", task: "Audio Sync", dueDate: "2026-12-04", assignee: "", startTime: "", endTime: "", target: 100, status: "Pending" }
    ];

    function getSampleLogs() {
      const now = new Date();
      const todayStr = now.toISOString().split("T")[0];
      const yest = new Date(now.getTime() - 86400000).toISOString().split("T")[0];
      return [
        {
          id: "LOG-101", date: todayStr, project: "Scholastic_Magazine_26_27", isbn: "978-1-338-90100", title: "Scholastic News Oct",
          type: "Pages", uom: 24, stage: "Alpha", task: "Pagination", dueDate: todayStr, assignee: "Sridharshan",
          startTime: `${todayStr}T09:00:00`, endTime: `${todayStr}T10:45:00`, durationHours: 1.75,
          shiftTarget: 100, efficiency: 110, remarks: "Completed ahead of schedule"
        },
        {
          id: "LOG-102", date: yest, project: "BH365_50Stars_Reading_Order", isbn: "978-0-544-77209", title: "BH365 Reader Vol 1",
          type: "Pages", uom: 365, stage: "Beta", task: "Reading Order", dueDate: yest, assignee: "Nusrath",
          startTime: `${yest}T09:15:00`, endTime: `${yest}T17:15:00`, durationHours: 8.0,
          shiftTarget: 350, efficiency: 104, remarks: "Clean validation"
        },
        {
          id: "LOG-103", date: yest, project: "Haremi_FL_ePub_WCAG_2024", isbn: "978-1-789-44110", title: "FL Math WCAG Unit 1",
          type: "Pages", uom: 84, stage: "Gold", task: "Accessibility(NVDA)", dueDate: yest, assignee: "Divya",
          startTime: `${yest}T09:30:00`, endTime: `${yest}T17:30:00`, durationHours: 8.0,
          shiftTarget: 80, efficiency: 105, remarks: "NVDA & Alt Text verified"
        }
      ];
    }

    function getInventory() {
      const raw = localStorage.getItem("dt_ebook_inv_v1");
      if (!raw) {
        localStorage.setItem("dt_ebook_inv_v1", JSON.stringify(DEFAULT_INVENTORY));
        return DEFAULT_INVENTORY;
      }
      return JSON.parse(raw);
    }
    function saveInventory(data) {
      localStorage.setItem("dt_ebook_inv_v1", JSON.stringify(data));
    }

    function getActiveTasks() {
      return JSON.parse(localStorage.getItem("dt_ebook_active_v1") || "{}");
    }
    function saveActiveTasks(data) {
      localStorage.setItem("dt_ebook_active_v1", JSON.stringify(data));
    }

    function getLogs() {
      const raw = localStorage.getItem("dt_ebook_logs_v1");
      if (!raw) {
        const sample = getSampleLogs();
        localStorage.setItem("dt_ebook_logs_v1", JSON.stringify(sample));
        return sample;
      }
      return JSON.parse(raw);
    }
    function saveLogs(data) {
      localStorage.setItem("dt_ebook_logs_v1", JSON.stringify(data));
    }

    window.currentUser = null;
    let currentReportPeriod = "daily";
    let chartInstance = null;

    setInterval(() => {
      const now = new Date();
      const clockEl = document.getElementById("liveClock");
      if (clockEl) clockEl.textContent = now.toLocaleTimeString();

      if (window.currentUser) {
        updateLiveTimerDisplay();
        renderOccupancyTable();
      }
    }, 1000);

    function quickLogin(userKey) {
      const u = USERS[userKey];
      document.getElementById("loginUser").value = u ? u.name : userKey;
      document.getElementById("loginPass").value = "1234";
      doLogin(userKey, "1234");
    }

    function handleLogin(e) {
      if (e) e.preventDefault();
      const rawInput = document.getElementById("loginUser").value.trim().toUpperCase();
      const pin = document.getElementById("loginPass").value.trim();
      doLogin(rawInput, pin);
    }

    function doLogin(uid, pin) {
      const errEl = document.getElementById("loginError");
      const user = USERS[uid];
      if (!user || user.pin !== pin) {
        errEl.textContent = "Invalid Name/ID or PIN. Use Mathiyazhagan, Sridharshan, Nusrath, Sharmila, Rasiga, Suguna, Divya, or Delith with PIN 1234.";
        errEl.classList.remove("hidden");
        return;
      }

      errEl.classList.add("hidden");
      window.currentUser = user;
      sessionStorage.setItem("dt_ebook_session", JSON.stringify(user));
      initAppShell();
    }

    function logout() {
      window.currentUser = null;
      sessionStorage.removeItem("dt_ebook_session");
      document.getElementById("appShell").classList.add("hidden");
      document.getElementById("loginScreen").classList.remove("hidden");
    }

    function resetDemoData() {
      if (confirm("Reset inventory and logs back to default sample data?")) {
        localStorage.removeItem("dt_ebook_inv_v1");
        localStorage.removeItem("dt_ebook_active_v1");
        localStorage.removeItem("dt_ebook_logs_v1");
        alert("Sample data reset complete.");
      }
    }

    function populateStaticDropdowns() {
      const selStage = document.getElementById("selStage");
      const newStage = document.getElementById("newInvStage");
      const invStageFilter = document.getElementById("invStageFilter");
      selStage.innerHTML = "";
      newStage.innerHTML = "";
      invStageFilter.innerHTML = `<option value="ALL">All Stages</option>`;
      STAGE_OPTIONS.forEach(s => {
        selStage.innerHTML += `<option value="${s}">${s}</option>`;
        newStage.innerHTML += `<option value="${s}">${s}</option>`;
        invStageFilter.innerHTML += `<option value="${s}">${s}</option>`;
      });

      const selTask = document.getElementById("selTaskType");
      const newTask = document.getElementById("newInvTask");
      selTask.innerHTML = "";
      newTask.innerHTML = "";
      TASK_OPTIONS.forEach(t => {
        selTask.innerHTML += `<option value="${t}">${t}</option>`;
        newTask.innerHTML += `<option value="${t}">${t}</option>`;
      });

      const newType = document.getElementById("newInvType");
      newType.innerHTML = "";
      TYPE_OPTIONS.forEach(tp => {
        newType.innerHTML += `<option value="${tp}">${tp}</option>`;
      });

      const newAssignee = document.getElementById("newInvAssignee");
      newAssignee.innerHTML = `<option value="">-- Unassigned --</option>`;
      ASSIGNEE_LIST.forEach(a => {
        newAssignee.innerHTML += `<option value="${a}">${a}</option>`;
      });
    }

    function initAppShell() {
      document.getElementById("loginScreen").classList.add("hidden");
      document.getElementById("appShell").classList.remove("hidden");
      document.getElementById("currentUserName").textContent = window.currentUser.name;
      document.getElementById("currentUserRole").textContent = window.currentUser.role;

      populateStaticDropdowns();

      const resSel = document.getElementById("taskResourceSelect");
      resSel.innerHTML = "";
      ASSIGNEE_LIST.forEach(name => {
        const opt = document.createElement("option");
        opt.value = name;
        opt.textContent = name;
        resSel.appendChild(opt);
      });

      if (window.currentUser.key !== "ADMIN") {
        resSel.value = window.currentUser.name;
        resSel.disabled = true;
      } else {
        resSel.value = "Mathiyazhagan";
        resSel.disabled = false;
        resSel.onchange = () => window.refreshAllViews();
      }

      const repFilter = document.getElementById("repResourceFilter");
      repFilter.innerHTML = `<option value="ALL">All Assignees</option>`;
      ASSIGNEE_LIST.forEach(name => {
        const opt = document.createElement("option");
        opt.value = name;
        opt.textContent = name;
        repFilter.appendChild(opt);
      });

      window.refreshAllViews();
    }

    window.refreshAllViews = function () {
      populateProjectDropdowns();
      checkRunningTaskUI();
      renderOccupancyTable();
      renderInventoryTable();
      renderReports();
    };

    function switchTab(tabName) {
      ["workspace", "inventory", "reports"].forEach(t => {
        document.getElementById(`tab-${t}`).classList.add("hidden");
        const btn = document.getElementById(`tabBtn-${t}`);
        if (btn) {
          btn.classList.remove("tab-active");
          btn.classList.add("text-slate-600");
        }
      });
      document.getElementById(`tab-${tabName}`).classList.remove("hidden");
      const activeBtn = document.getElementById(`tabBtn-${tabName}`);
      if (activeBtn) {
        activeBtn.classList.add("tab-active");
        activeBtn.classList.remove("text-slate-600");
      }
      if (tabName === "reports") renderReports();
    }

    // ==================== CASCADING INVENTORY DROPDOWNS ====================
    function populateProjectDropdowns() {
      const inv = getInventory();
      const projects = [...new Set(inv.map(i => i.project))];

      const selProj = document.getElementById("selProject");
      const prevVal = selProj.value;
      selProj.innerHTML = `<option value="">-- Choose Project ID&amp; Name --</option>`;
      projects.forEach(p => {
        const opt = document.createElement("option");
        opt.value = p;
        opt.textContent = p;
        selProj.appendChild(opt);
      });
      if (projects.includes(prevVal)) selProj.value = prevVal;

      const invProjFilter = document.getElementById("invProjectFilter");
      const prevFilter = invProjFilter.value;
      invProjFilter.innerHTML = `<option value="ALL">All Projects</option>`;
      projects.forEach(p => {
        const opt = document.createElement("option");
        opt.value = p;
        opt.textContent = p;
        invProjFilter.appendChild(opt);
      });
      if (prevFilter) invProjFilter.value = prevFilter;
    }

    function onProjectChange() {
      const proj = document.getElementById("selProject").value;
      const selIsbn = document.getElementById("selIsbn");
      const selTitle = document.getElementById("selTitleItem");
      selIsbn.innerHTML = `<option value="">-- Choose Ebook_ISBN --</option>`;
      selTitle.innerHTML = `<option value="">-- Choose Title Name --</option>`;
      document.getElementById("selectedFileCard").classList.add("hidden");
      document.getElementById("selectedFilePlaceholder").classList.remove("hidden");
      document.getElementById("btnStartTask").disabled = true;

      if (!proj) return;
      const inv = getInventory().filter(i => i.project === proj && i.status === "Pending");
      const isbns = [...new Set(inv.map(i => i.isbn))];
      isbns.forEach(isbn => {
        const opt = document.createElement("option");
        opt.value = isbn;
        opt.textContent = isbn;
        selIsbn.appendChild(opt);
      });
    }

    function onIsbnChange() {
      const proj = document.getElementById("selProject").value;
      const isbn = document.getElementById("selIsbn").value;
      const selTitle = document.getElementById("selTitleItem");
      selTitle.innerHTML = `<option value="">-- Choose Title Name --</option>`;
      document.getElementById("selectedFileCard").classList.add("hidden");
      document.getElementById("selectedFilePlaceholder").classList.remove("hidden");
      document.getElementById("btnStartTask").disabled = true;

      if (!isbn) return;
      const items = getInventory().filter(i => i.project === proj && i.isbn === isbn && i.status === "Pending");
      items.forEach(item => {
        const opt = document.createElement("option");
        opt.value = item.id;
        opt.textContent = `${item.title} [${item.uom} ${item.type}]`;
        selTitle.appendChild(opt);
      });
    }

    function onTitleItemChange() {
      const invId = document.getElementById("selTitleItem").value;
      const card = document.getElementById("selectedFileCard");
      const ph = document.getElementById("selectedFilePlaceholder");
      const btnStart = document.getElementById("btnStartTask");

      if (!invId) {
        card.classList.add("hidden");
        ph.classList.remove("hidden");
        btnStart.disabled = true;
        return;
      }

      const item = getInventory().find(i => i.id === invId);
      if (!item) return;

      document.getElementById("selStage").value = item.stage || "Alpha";
      document.getElementById("selTaskType").value = item.task || "Pagination";

      document.getElementById("infoType").textContent = item.type;
      document.getElementById("infoTotalUom").textContent = `${item.uom}`;
      document.getElementById("infoDueDate").textContent = item.dueDate || "-";
      document.getElementById("infoTarget").textContent = `${item.target} / shift`;

      card.classList.remove("hidden");
      ph.classList.add("hidden");
      const activeTasks = getActiveTasks();
      const targetAssignee = document.getElementById("taskResourceSelect").value;
      btnStart.disabled = Boolean(activeTasks[targetAssignee]);
    }

    // ==================== START & COMPLETE TASK FLOW ====================
    function startTask() {
      const assignee = document.getElementById("taskResourceSelect").value;
      const invId = document.getElementById("selTitleItem").value;
      const chosenStage = document.getElementById("selStage").value;
      const chosenTask = document.getElementById("selTaskType").value;
      if (!assignee || !invId) return;

      const activeTasks = getActiveTasks();
      if (activeTasks[assignee]) {
        alert("This Assignee already has an active running task. Complete it first.");
        return;
      }

      const inv = getInventory();
      const itemIdx = inv.findIndex(i => i.id === invId);
      if (itemIdx === -1 || inv[itemIdx].status !== "Pending") {
        alert("Selected title is already picked.");
        window.refreshAllViews();
        return;
      }

      const nowIso = new Date().toISOString();
      inv[itemIdx].status = "In Progress";
      inv[itemIdx].assignee = assignee;
      inv[itemIdx].stage = chosenStage;
      inv[itemIdx].task = chosenTask;
      inv[itemIdx].startTime = nowIso;
      saveInventory(inv);

      activeTasks[assignee] = {
        invId: inv[itemIdx].id,
        project: inv[itemIdx].project,
        isbn: inv[itemIdx].isbn,
        title: inv[itemIdx].title,
        type: inv[itemIdx].type,
        uom: inv[itemIdx].uom,
        stage: chosenStage,
        task: chosenTask,
        dueDate: inv[itemIdx].dueDate,
        target: inv[itemIdx].target,
        startTime: nowIso
      };
      saveActiveTasks(activeTasks);

      document.getElementById("selectedFileCard").classList.add("hidden");
      document.getElementById("selectedFilePlaceholder").classList.remove("hidden");
      window.refreshAllViews();
    }

    function checkRunningTaskUI() {
      const assignee = document.getElementById("taskResourceSelect").value;
      const activeTasks = getActiveTasks();
      const task = activeTasks[assignee];

      const runBox = document.getElementById("runningTaskBox");
      const startRow = document.getElementById("startActionRow");
      const badge = document.getElementById("activeTaskBadge");

      if (task) {
        runBox.classList.remove("hidden");
        startRow.classList.add("hidden");
        badge.classList.remove("hidden");
        document.getElementById("runTitle").textContent = `${task.project} | ${task.isbn} — ${task.title}`;
        const st = new Date(task.startTime);
        document.getElementById("runMeta").textContent = `Stage: ${task.stage} • Task: ${task.task} • Start Time: ${st.toLocaleTimeString()} • Total UOM: ${task.uom} (${task.type})`;
        document.getElementById("completedUnitsInput").value = task.uom;
        updateLiveTimerDisplay();
      } else {
        runBox.classList.add("hidden");
        startRow.classList.remove("hidden");
        badge.classList.add("hidden");
      }
    }

    function updateLiveTimerDisplay() {
      const assignee = document.getElementById("taskResourceSelect").value;
      const task = getActiveTasks()[assignee];
      if (!task) return;
      const diffSec = Math.max(1, Math.floor((Date.now() - new Date(task.startTime).getTime()) / 1000));
      const hrs = String(Math.floor(diffSec / 3600)).padStart(2, "0");
      const mins = String(Math.floor((diffSec % 3600) / 60)).padStart(2, "0");
      const secs = String(diffSec % 60).padStart(2, "0");
      document.getElementById("liveTimerDisplay").textContent = `${hrs}:${mins}:${secs}`;
    }

    function completeActiveTask() {
      const assignee = document.getElementById("taskResourceSelect").value;
      const activeTasks = getActiveTasks();
      const task = activeTasks[assignee];
      if (!task) return;

      const completedUom = parseFloat(document.getElementById("completedUnitsInput").value) || task.uom;
      const remarks = document.getElementById("completedRemarksInput").value.trim() || "Completed";
      const endObj = new Date();
      const endIso = endObj.toISOString();
      const startObj = new Date(task.startTime);

      const rawHours = (endObj.getTime() - startObj.getTime()) / (1000 * 3600);
      const durationHours = Math.max(0.05, parseFloat(rawHours.toFixed(2)));

      const hourlyTarget = task.target / 8;
      const expectedUnits = hourlyTarget * durationHours;
      const efficiency = Math.min(250, Math.round((completedUom / expectedUnits) * 100));

      const logs = getLogs();
      logs.unshift({
        id: "LOG-" + Date.now(),
        date: endIso.split("T")[0],
        project: task.project,
        isbn: task.isbn,
        title: task.title,
        type: task.type,
        uom: completedUom,
        stage: task.stage,
        task: task.task,
        dueDate: task.dueDate,
        assignee: assignee,
        startTime: task.startTime,
        endTime: endIso,
        durationHours: durationHours,
        shiftTarget: task.target,
        efficiency: efficiency,
        remarks: remarks
      });
      saveLogs(logs);

      const inv = getInventory();
      const idx = inv.findIndex(i => i.id === task.invId);
      if (idx !== -1) {
        inv[idx].status = "Completed";
        inv[idx].endTime = endIso;
        saveInventory(inv);
      }

      delete activeTasks[assignee];
      saveActiveTasks(activeTasks);

      document.getElementById("completedRemarksInput").value = "";
      window.refreshAllViews();
    }

    // ==================== BOTTOM TABLE: LIVE TEAM OCCUPANCY ====================
    function renderOccupancyTable() {
      const activeTasks = getActiveTasks();
      const logs = getLogs();
      const todayStr = new Date().toISOString().split("T")[0];
      const todayLogs = logs.filter(l => l.date === todayStr);

      document.getElementById("kpiTodayCompleted").textContent = todayLogs.length;
      const totalUnitsToday = todayLogs.reduce((acc, l) => acc + l.uom, 0);
      document.getElementById("kpiTodayPages").textContent = `${totalUnitsToday} UOM`;

      let occupiedCount = 0;
      const tbody = document.getElementById("teamOccupancyTableBody");
      tbody.innerHTML = "";

      ASSIGNEE_LIST.forEach(name => {
        const task = activeTasks[name];
        const isOccupied = Boolean(task);
        if (isOccupied && PRODUCTION_TEAM.includes(name)) occupiedCount++;

        const roleTxt = name === "Mathiyazhagan" ? "Team Lead" : "Resource";
        let timerTxt = "-";
        if (isOccupied) {
          const diffSec = Math.max(1, Math.floor((Date.now() - new Date(task.startTime).getTime()) / 1000));
          const h = String(Math.floor(diffSec / 3600)).padStart(2, "0");
          const m = String(Math.floor((diffSec % 3600) / 60)).padStart(2, "0");
          const s = String(diffSec % 60).padStart(2, "0");
          timerTxt = `${h}:${m}:${s}`;
        }

        const stFmt = isOccupied ? new Date(task.startTime).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "-";

        const tr = document.createElement("tr");
        tr.className = isOccupied ? "bg-blue-50/50" : "";
        tr.innerHTML = `
          <td class="py-2.5 px-3 font-bold text-slate-900">${name}</td>
          <td class="py-2.5 px-3 text-slate-500">${roleTxt}</td>
          <td class="py-2.5 px-3 text-center">
            <span class="px-2.5 py-0.5 rounded-full text-[11px] font-semibold ${isOccupied ? "badge-occupied" : "badge-idle"}">
              ${isOccupied ? "Occupied" : "Idle"}
            </span>
          </td>
          <td class="py-2.5 px-3 text-slate-700">${isOccupied ? task.project : "-"}</td>
          <td class="py-2.5 px-3 font-mono text-slate-600">${isOccupied ? task.isbn : "-"}</td>
          <td class="py-2.5 px-3 font-medium text-slate-800">${isOccupied ? task.title : "-"}</td>
          <td class="py-2.5 px-3 text-slate-600">${isOccupied ? task.stage : "-"}</td>
          <td class="py-2.5 px-3 text-slate-600">${isOccupied ? task.task : "-"}</td>
          <td class="py-2.5 px-3 text-slate-600">${stFmt}</td>
          <td class="py-2.5 px-3 text-right font-mono font-bold ${isOccupied ? "text-blue-700" : "text-slate-400"}">${timerTxt}</td>
        `;
        tbody.appendChild(tr);
      });

      const idleCount = Math.max(0, 7 - occupiedCount);
      const pct = Math.round((occupiedCount / 7) * 100);
      document.getElementById("kpiOccupied").textContent = occupiedCount;
      document.getElementById("kpiOccupiedPct").textContent = `${pct}% Active`;
      document.getElementById("kpiIdle").textContent = idleCount;
    }

    // ==================== INVENTORY MANAGEMENT ====================
    function renderInventoryTable() {
      const inv = getInventory();
      const search = document.getElementById("invSearch").value.toLowerCase();
      const projFilter = document.getElementById("invProjectFilter").value;
      const stageFilter = document.getElementById("invStageFilter").value;
      const statusFilter = document.getElementById("invStatusFilter").value;

      const filtered = inv.filter(item => {
        const matchText = `${item.project} ${item.isbn} ${item.title} ${item.assignee}`.toLowerCase().includes(search);
        const matchProj = projFilter === "ALL" || item.project === projFilter;
        const matchStage = stageFilter === "ALL" || item.stage === stageFilter;
        const matchStat = statusFilter === "ALL" || item.status === statusFilter;
        return matchText && matchProj && matchStage && matchStat;
      });

      const tbody = document.getElementById("inventoryTableBody");
      tbody.innerHTML = "";
      filtered.forEach(item => {
        let badgeCls = "bg-slate-100 text-slate-700";
        if (item.status === "In Progress") badgeCls = "badge-inprogress";
        if (item.status === "Completed") badgeCls = "badge-idle";

        const stFmt = item.startTime ? new Date(item.startTime).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "-";
        const etFmt = item.endTime ? new Date(item.endTime).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "-";

        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td class="py-2.5 px-2.5 font-medium text-slate-900">${item.project}</td>
          <td class="py-2.5 px-2.5 font-mono text-slate-700">${item.isbn}</td>
          <td class="py-2.5 px-2.5 font-semibold text-slate-800">${item.title}</td>
          <td class="py-2.5 px-2.5 text-slate-600">${item.type}</td>
          <td class="py-2.5 px-2.5 text-right font-bold text-slate-900">${item.uom}</td>
          <td class="py-2.5 px-2.5"><span class="px-2 py-0.5 rounded bg-slate-100 text-slate-700 font-medium">${item.stage}</span></td>
          <td class="py-2.5 px-2.5 text-slate-700">${item.task}</td>
          <td class="py-2.5 px-2.5 text-slate-600">${item.dueDate || "-"}</td>
          <td class="py-2.5 px-2.5 font-medium text-slate-800">${item.assignee || "-"}</td>
          <td class="py-2.5 px-2.5 text-slate-600">${stFmt}</td>
          <td class="py-2.5 px-2.5 text-slate-600">${etFmt}</td>
          <td class="py-2.5 px-2.5 text-right whitespace-nowrap">
            <span class="px-2 py-0.5 rounded-full text-[10px] font-semibold mr-2 ${badgeCls}">${item.status}</span>
            <button type="button" onclick="deleteInventoryItem('${item.id}')" class="text-red-600 hover:underline font-medium">Delete</button>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function toggleAddModal(show) {
      document.getElementById("addInvModal").classList.toggle("hidden", !show);
      if (show) {
        document.getElementById("newInvDueDate").value = new Date().toISOString().split("T")[0];
      }
    }

    function handleAddInventory(e) {
      e.preventDefault();
      const proj = document.getElementById("newInvProject").value.trim();
      const inv = getInventory();
      inv.push({
        id: "INV-" + Date.now(),
        project: proj,
        isbn: document.getElementById("newInvIsbn").value.trim(),
        title: document.getElementById("newInvTitle").value.trim(),
        type: document.getElementById("newInvType").value,
        uom: parseInt(document.getElementById("newInvUom").value, 10),
        stage: document.getElementById("newInvStage").value,
        task: document.getElementById("newInvTask").value,
        dueDate: document.getElementById("newInvDueDate").value,
        assignee: document.getElementById("newInvAssignee").value,
        startTime: "",
        endTime: "",
        target: parseInt(document.getElementById("newInvTarget").value, 10) || PROJECT_BENCHMARKS[proj] || 100,
        status: "Pending"
      });
      saveInventory(inv);
      toggleAddModal(false);
      window.refreshAllViews();
    }

    function deleteInventoryItem(id) {
      if (!confirm("Remove this row from inventory?")) return;
      const inv = getInventory().filter(i => i.id !== id);
      saveInventory(inv);
      window.refreshAllViews();
    }

    function downloadInventoryTemplate() {
      const csv = [
        "Project ID& Name,Ebook_ISBN,Title Name,Type,Total UOM,Stage,Task,Due Date,Assignee,Start Time,End Time",
        "Scholastic_Magazine_26_27,978-1-338-90105,Scholastic Science Jan,Pages,32,Alpha,Pagination,2026-12-06,Sridharshan,,",
        "BH365_50Stars_Reading_Order,978-0-544-77215,BH365 Anthology Vol 2,Chapters,12,Beta,Reading Order,2026-12-07,Nusrath,,",
        "OUP_Phase8_2026-2027,OUP-P8-BATCH-02,OUP Interactive Pack,Assets - Audio/Video,100,Alpha Update,Audio Sync,2026-12-08,Divya,,"
      ].join("\n");
      triggerCsvDownload(csv, "DT_eBook_Inventory_Template.csv");
    }

    function handleCsvUpload(event) {
      const file = event.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = function (e) {
        const lines = e.target.result.split(/\r?\n/).filter(l => l.trim());
        const inv = getInventory();
        let added = 0;
        for (let i = 1; i < lines.length; i++) {
          const cols = lines[i].split(",").map(c => c.trim());
          if (cols.length >= 5) {
            const proj = cols[0];
            const defaultTarget = PROJECT_BENCHMARKS[proj] || 100;
            inv.push({
              id: "INV-" + Date.now() + "-" + i,
              project: proj,
              isbn: cols[1] || "-",
              title: cols[2] || "Untitled",
              type: cols[3] || "Pages",
              uom: parseInt(cols[4], 10) || 10,
              stage: cols[5] || "Alpha",
              task: cols[6] || "Pagination",
              dueDate: cols[7] || "",
              assignee: cols[8] || "",
              startTime: cols[9] || "",
              endTime: cols[10] || "",
              target: defaultTarget,
              status: "Pending"
            });
            added++;
          }
        }
        saveInventory(inv);
        window.refreshAllViews();
        alert(`Successfully imported ${added} rows!`);
      };
      reader.readAsText(file);
    }

    // ==================== PRODUCTIVITY REPORTS (DAILY / WEEKLY / MONTHLY) ====================
    function setReportPeriod(period) {
      currentReportPeriod = period;
      ["daily", "weekly", "monthly"].forEach(p => {
        const btn = document.getElementById(`repBtn-${p}`);
        if (p === period) {
          btn.className = "px-3 py-1.5 text-xs font-semibold rounded-md bg-white text-blue-600 shadow-sm";
        } else {
          btn.className = "px-3 py-1.5 text-xs font-semibold rounded-md text-slate-600";
        }
      });
      renderReports();
    }

    function getFilteredLogsForReport() {
      const logs = getLogs();
      const resFilter = document.getElementById("repResourceFilter").value;
      const now = new Date();
      const todayStr = now.toISOString().split("T")[0];

      return logs.filter(l => {
        if (resFilter !== "ALL" && l.assignee !== resFilter) return false;
        const logDate = new Date(l.date + "T00:00:00");
        const diffDays = (now - logDate) / (1000 * 3600 * 24);
        if (currentReportPeriod === "daily") return l.date === todayStr;
        if (currentReportPeriod === "weekly") return diffDays <= 7;
        if (currentReportPeriod === "monthly") return diffDays <= 31;
        return true;
      });
    }

    function renderReports() {
      const logs = getFilteredLogsForReport();
      document.getElementById("repTotalTasks").textContent = logs.length;

      const pages = logs.filter(l => l.type === "Pages").reduce((s, l) => s + l.uom, 0);
      const others = logs.filter(l => l.type !== "Pages").reduce((s, l) => s + l.uom, 0);
      const avgEff = logs.length ? Math.round(logs.reduce((s, l) => s + l.efficiency, 0) / logs.length) : 0;

      document.getElementById("repTotalPages").textContent = pages.toLocaleString();
      document.getElementById("repTotalAssets").textContent = others.toLocaleString();
      document.getElementById("repAvgEff").textContent = `${avgEff}%`;

      const scorecardBody = document.getElementById("resourceScorecardBody");
      scorecardBody.innerHTML = "";

      const chartLabels = [];
      const chartValues = [];

      ASSIGNEE_LIST.forEach(name => {
        const rLogs = logs.filter(l => l.assignee === name);
        const rPages = rLogs.filter(l => l.type === "Pages").reduce((s, l) => s + l.uom, 0);
        const rOther = rLogs.filter(l => l.type !== "Pages").reduce((s, l) => s + l.uom, 0);
        const rHours = rLogs.reduce((s, l) => s + l.durationHours, 0).toFixed(2);
        const rEff = rLogs.length ? Math.round(rLogs.reduce((s, l) => s + l.efficiency, 0) / rLogs.length) : 0;

        chartLabels.push(name);
        chartValues.push(rEff);

        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td class="py-2 pr-2 font-semibold text-slate-800">${name}</td>
          <td class="py-2 px-2 text-center">${rLogs.length}</td>
          <td class="py-2 px-2 text-right font-medium">${rPages.toLocaleString()}</td>
          <td class="py-2 px-2 text-right font-medium">${rOther.toLocaleString()}</td>
          <td class="py-2 px-2 text-right text-slate-600">${rHours}h</td>
          <td class="py-2 pl-2 text-right font-bold ${rEff >= 100 ? "text-emerald-600" : (rEff > 0 ? "text-amber-600" : "text-slate-400")}">${rEff}%</td>
        `;
        scorecardBody.appendChild(tr);
      });

      const canvas = document.getElementById("productivityChart");
      if (canvas && typeof Chart !== "undefined") {
        const ctx = canvas.getContext("2d");
        if (chartInstance) chartInstance.destroy();
        chartInstance = new Chart(ctx, {
          type: "bar",
          data: {
            labels: chartLabels,
            datasets: [{
              label: "Productivity Efficiency %",
              data: chartValues,
              backgroundColor: "#2563eb",
              borderRadius: 6
            }]
          },
          options: {
            responsive: true,
            scales: { y: { beginAtZero: true, max: 160 } },
            plugins: { legend: { display: false } }
          }
        });
      }

      const logBody = document.getElementById("detailedLogBody");
      logBody.innerHTML = "";
      logs.forEach(l => {
        const st = new Date(l.startTime).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
        const et = new Date(l.endTime).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td class="py-2 px-2.5 text-slate-700">${l.project}</td>
          <td class="py-2 px-2.5 font-mono text-slate-600">${l.isbn}</td>
          <td class="py-2 px-2.5 font-semibold text-slate-800">${l.title}</td>
          <td class="py-2 px-2.5 text-slate-600">${l.type}</td>
          <td class="py-2 px-2.5 text-right font-bold">${l.uom}</td>
          <td class="py-2 px-2.5 text-slate-700">${l.stage}</td>
          <td class="py-2 px-2.5 text-slate-700">${l.task}</td>
          <td class="py-2 px-2.5 text-slate-600">${l.dueDate || "-"}</td>
          <td class="py-2 px-2.5 font-semibold text-slate-900">${l.assignee}</td>
          <td class="py-2 px-2.5 text-slate-600">${st}</td>
          <td class="py-2 px-2.5 text-slate-600">${et}</td>
          <td class="py-2 px-2.5 text-right font-bold ${l.efficiency >= 100 ? "text-emerald-600" : "text-amber-600"}">${l.efficiency}%</td>
        `;
        logBody.appendChild(tr);
      });
    }

    function exportReportCsv() {
      const logs = getFilteredLogsForReport();
      const headers = [
        "Project ID& Name",
        "Ebook_ISBN",
        "Title Name",
        "Type",
        "Total UOM",
        "Stage",
        "Task",
        "Due Date",
        "Assignee",
        "Start Time",
        "End Time",
        "Duration (Hrs)",
        "Efficiency %",
        "Remarks"
      ];
      const rows = logs.map(l => [
        `"${l.project}"`,
        l.isbn,
        `"${l.title}"`,
        `"${l.type}"`,
        l.uom,
        `"${l.stage}"`,
        `"${l.task}"`,
        l.dueDate || "",
        l.assignee,
        new Date(l.startTime).toLocaleTimeString(),
        new Date(l.endTime).toLocaleTimeString(),
        l.durationHours,
        `${l.efficiency}%`,
        `"${l.remarks}"`
      ].join(","));

      const csvContent = [headers.join(","), ...rows].join("\n");
      triggerCsvDownload(csvContent, `DT_eBook_Report_${currentReportPeriod.toUpperCase()}_${new Date().toISOString().split("T")[0]}.csv`);
    }

    function triggerCsvDownload(content, filename) {
      const blob = new Blob([content], { type: "text/csv;charset=utf-8;" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }

    window.addEventListener("DOMContentLoaded", () => {
      const savedUser = sessionStorage.getItem("dt_ebook_session");
      if (savedUser) {
        window.currentUser = JSON.parse(savedUser);
        initAppShell();
      }
    });
  </script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Generated updated index.html successfully!")
