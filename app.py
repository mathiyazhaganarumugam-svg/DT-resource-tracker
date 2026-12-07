<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DT(eBook) - Productivity Tracker</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    body { font-family: 'Inter', sans-serif; background-color: #f1f5f9; color: #0f172a; }
    .tab-active { border-bottom: 2px solid #2563eb; color: #2563eb; font-weight: 600; }
    .badge-occupied { background-color: #dbeafe; color: #1e40af; }
    .badge-idle { background-color: #dcfce7; color: #166534; }
    .badge-inprogress { background-color: #fef3c7; color: #92400e; }
    .badge-rfd { background-color: #dbeafe; color: #1e40af; }
    .badge-completed { background-color: #dcfce7; color: #166534; }
    .badge-hold { background-color: #fef3c7; color: #92400e; }
    .badge-rejected { background-color: #fee2e2; color: #991b1b; }
    .badge-yts { background-color: #e0e7ff; color: #3730a3; }
    .badge-fixes { background-color: #ffedd5; color: #9a3412; }
    .excel-th {
      background-color: #d9e4e8;
      color: #0f172a;
      font-weight: 700;
      border: 1px solid #94a3b8;
      padding: 6px 5px;
      text-align: center;
      font-size: 11px;
      line-height: 1.2;
      word-wrap: break-word;
    }
    .excel-td {
      border: 1px solid #cbd5e1;
      padding: 4px 4px;
      background-color: #ffffff;
      vertical-align: middle;
      font-size: 11px;
      word-wrap: break-word;
    }
    .excel-input, .excel-select {
      width: 100%;
      border: 1px solid #cbd5e1;
      border-radius: 4px;
      padding: 4px 4px;
      font-size: 11px;
      background-color: #ffffff;
      color: #0f172a;
      outline: none;
    }
    .excel-input:focus, .excel-select:focus {
      border-color: #2563eb;
      box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15);
    }
    .excel-select:disabled {
      background-color: #f8fafc;
      color: #475569;
      cursor: not-allowed;
    }
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- ==================== LOGIN SCREEN ==================== -->
  <div id="loginScreen" class="min-h-screen flex items-center justify-center p-4 bg-gradient-to-br from-slate-100 via-blue-50 to-indigo-100">
    <div class="w-full max-w-md bg-white rounded-3xl shadow-xl border border-slate-200/80 overflow-hidden">
      <div class="bg-gradient-to-r from-blue-700 via-blue-600 to-indigo-700 px-8 py-7 text-center text-white">
        <div class="w-12 h-12 rounded-2xl bg-white/15 backdrop-blur-sm border border-white/25 flex items-center justify-center mx-auto mb-3 shadow-inner">
          <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
          </svg>
        </div>
        <h1 class="text-xl font-bold tracking-tight">DT(eBook) - Productivity Tracker</h1>
      </div>

      <div class="p-8">
        <h2 class="text-lg font-bold text-slate-800 mb-5 text-center">Team Sign In</h2>

        <form id="loginForm" onsubmit="handleLogin(event)" class="space-y-4">
          <div>
            <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 mb-1.5">Assignee Name / ID</label>
            <input type="text" id="loginUser" placeholder="Enter your Name or ID" required
              class="w-full px-4 py-3 rounded-xl border border-slate-300 bg-slate-50/60 focus:bg-white focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none text-sm transition" />
          </div>
          <div>
            <label class="block text-xs font-semibold uppercase tracking-wider text-slate-600 mb-1.5">Password / PIN</label>
            <input type="password" id="loginPass" placeholder="••••" required
              class="w-full px-4 py-3 rounded-xl border border-slate-300 bg-slate-50/60 focus:bg-white focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none text-sm transition" />
          </div>
          <div id="loginError" class="hidden text-xs text-red-600 bg-red-50 p-3 rounded-xl border border-red-200"></div>
          <button type="submit" class="w-full py-3 px-4 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-xl shadow-md shadow-blue-600/20 transition text-sm">
            Sign In to Workspace
          </button>
        </form>

        <div class="mt-6 pt-4 border-t border-slate-100 flex items-center justify-between">
          <span id="loginSyncBadge" class="text-[11px] font-medium text-slate-400">Cloud Sync: Checking...</span>
        </div>
      </div>
    </div>
  </div>

  <!-- ==================== MAIN APP SHELL ==================== -->
  <div id="appShell" class="hidden min-h-screen flex flex-col">
    <!-- Top Navbar -->
    <header class="bg-white border-b border-slate-200 sticky top-0 z-30">
      <div class="w-full mx-auto px-3 sm:px-5 h-16 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="w-9 h-9 rounded-lg bg-blue-600 text-white flex items-center justify-center font-bold text-sm">DT</div>
          <div>
            <div class="font-bold text-slate-900 leading-tight">DT(eBook) - Productivity Tracker</div>
            <div class="text-xs text-slate-500 flex items-center gap-2">
              <span id="liveClock">--:--:--</span>
              <span>&bull;</span>
              <span id="cloudStatusIndicator" class="text-amber-600 font-medium">&#9679; Local Mode</span>
            </div>
          </div>
        </div>

        <!-- Navigation Tabs -->
        <nav class="hidden md:flex items-center gap-6 h-full">
          <button type="button" onclick="switchTab('workspace')" id="tabBtn-workspace" class="tab-active h-full px-1 text-sm flex items-center gap-2">
            Task Workspace
          </button>
          <button type="button" onclick="switchTab('inventory')" id="tabBtn-inventory" class="hidden text-slate-600 hover:text-slate-900 h-full px-1 text-sm flex items-center gap-2">
            Inventory Sheet (Google Sheet Sync)
          </button>
          <button type="button" onclick="switchTab('projects')" id="tabBtn-projects" class="hidden text-slate-600 hover:text-slate-900 h-full px-1 text-sm flex items-center gap-2">
            Project &amp; Task Master (Admin)
          </button>
          <button type="button" onclick="switchTab('reports')" id="tabBtn-reports" class="hidden text-slate-600 hover:text-slate-900 h-full px-1 text-sm flex items-center gap-2">
            Productivity Reports
          </button>
        </nav>

        <!-- User Profile & Cloud Sync & Logout -->
        <div class="flex items-center gap-2.5">
          <button type="button" onclick="manualCloudPull()" title="Sync latest data from Cloud now"
            class="px-2.5 py-1.5 text-xs font-semibold text-blue-700 bg-blue-50 hover:bg-blue-100 border border-blue-200 rounded-lg transition">
            &#8635; Sync
          </button>
          <button type="button" id="btnCloudSetup" onclick="toggleCloudConfigModal(true)"
            class="hidden px-2.5 py-1.5 text-xs font-semibold text-indigo-700 bg-indigo-50 hover:bg-indigo-100 border border-indigo-200 rounded-lg transition">
            Team Sync URL
          </button>
          <div class="text-right hidden sm:block pl-1">
            <div id="currentUserName" class="text-sm font-semibold text-slate-800">User</div>
            <div id="currentUserRole" class="text-xs text-slate-500">Role</div>
          </div>
          <button type="button" onclick="openLogoutConfirm()" class="px-3 py-1.5 text-xs font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 rounded-lg transition">
            Logout
          </button>
        </div>
      </div>

      <!-- Mobile Tabs -->
      <div class="md:hidden flex border-t border-slate-200 bg-slate-50">
        <button type="button" onclick="switchTab('workspace')" class="flex-1 py-2.5 text-xs font-semibold text-center border-r">Workspace</button>
        <button type="button" id="mobBtn-inventory" onclick="switchTab('inventory')" class="hidden flex-1 py-2.5 text-xs font-semibold text-center border-r">Inventory</button>
        <button type="button" id="mobBtn-projects" onclick="switchTab('projects')" class="hidden flex-1 py-2.5 text-xs font-semibold text-center border-r">Projects</button>
        <button type="button" id="mobBtn-reports" onclick="switchTab('reports')" class="hidden flex-1 py-2.5 text-xs font-semibold text-center">Reports</button>
      </div>
    </header>

    <!-- Main Content Container -->
    <main class="flex-1 w-full mx-auto px-2 sm:px-4 py-4 space-y-4">

      <!-- ==================== TAB 1: TASK WORKSPACE ==================== -->
      <section id="tab-workspace" class="space-y-4">
        <div class="grid grid-cols-2 lg:grid-cols-4 gap-3">
          <div class="bg-white px-4 py-3 rounded-xl border border-slate-200 shadow-sm flex items-center justify-between">
            <div>
              <div class="text-[11px] font-semibold text-slate-500 uppercase">Production Team</div>
              <div class="text-xl font-bold text-slate-900">7 <span class="text-xs font-normal text-slate-500">Resources (+ Lead)</span></div>
            </div>
          </div>
          <div class="bg-white px-4 py-3 rounded-xl border border-slate-200 shadow-sm flex items-center justify-between">
            <div>
              <div class="text-[11px] font-semibold text-blue-600 uppercase">Occupied Resources</div>
              <div id="kpiOccupied" class="text-xl font-bold text-blue-700">0</div>
            </div>
            <span id="kpiOccupiedPct" class="text-xs font-medium px-2.5 py-0.5 rounded-full badge-occupied">0% Active</span>
          </div>
          <div class="bg-white px-4 py-3 rounded-xl border border-slate-200 shadow-sm flex items-center justify-between">
            <div>
              <div class="text-[11px] font-semibold text-emerald-600 uppercase">Idle / Free Resources</div>
              <div id="kpiIdle" class="text-xl font-bold text-emerald-700">7</div>
            </div>
            <span class="text-xs font-medium px-2.5 py-0.5 rounded-full badge-idle">Available</span>
          </div>
          <div class="bg-white px-4 py-3 rounded-xl border border-slate-200 shadow-sm flex items-center justify-between">
            <div>
              <div class="text-[11px] font-semibold text-slate-500 uppercase">Today's Completed Tasks</div>
              <div id="kpiTodayCompleted" class="text-xl font-bold text-slate-900">0</div>
            </div>
            <span id="kpiTodayPages" class="text-xs font-medium text-slate-600">0 UOM</span>
          </div>
        </div>

        <!-- ==================== SINGLE HORIZONTAL ENTRY BAR ==================== -->
        <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-2 mb-2.5">
            <div>
              <h3 class="text-sm font-bold text-slate-900">Task Entry Sheet (Single Horizontal Row)</h3>
              <p class="text-[11px] text-slate-500">Only projects &amp; titles with <strong>QC Current Status = YTS / Yet to Start</strong> are shown here, sorted by earliest <strong>Client Due Date</strong>.</p>
            </div>
            <div class="flex items-center gap-2">
              <span class="text-xs text-slate-500">1-Shift Target: <strong id="infoTargetInline" class="text-slate-800">-</strong></span>
            </div>
          </div>

          <div class="w-full overflow-x-auto">
            <table class="w-full border-collapse table-fixed">
              <thead>
                <tr>
                  <th class="excel-th" style="width: 13%;">Project Name</th>
                  <th class="excel-th" style="width: 9%;">Ebook_ISBN</th>
                  <th class="excel-th" style="width: 12%;">Title Name</th>
                  <th class="excel-th" style="width: 7.5%;">Type</th>
                  <th class="excel-th" style="width: 5.5%;">Total UOM</th>
                  <th class="excel-th" style="width: 6.5%;">Stage</th>
                  <th class="excel-th" style="width: 9.5%;">Task</th>
                  <th class="excel-th" style="width: 8.5%;">Client Due Date</th>
                  <th class="excel-th" style="width: 8%;">Assignee</th>
                  <th class="excel-th" style="width: 6%;">Start Time</th>
                  <th class="excel-th" style="width: 7%;">Status</th>
                  <th class="excel-th" style="width: 7.5%;">Action</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td class="excel-td">
                    <select id="selProject" onchange="onProjectChange()" class="excel-select" title="Select Project">
                      <option value="">-- Project --</option>
                    </select>
                  </td>
                  <td class="excel-td">
                    <select id="selIsbn" onchange="onIsbnChange()" class="excel-select font-mono" title="Select ISBN">
                      <option value="">-- ISBN --</option>
                    </select>
                  </td>
                  <td class="excel-td">
                    <select id="selTitleItem" onchange="onTitleItemChange()" class="excel-select" title="Select Title">
                      <option value="">-- Title --</option>
                    </select>
                  </td>
                  <td class="excel-td">
                    <select id="selType" class="excel-select"></select>
                  </td>
                  <td class="excel-td">
                    <input type="number" id="inpTotalUom" min="1" placeholder="0" class="excel-input text-right font-bold text-blue-700" />
                  </td>
                  <td class="excel-td">
                    <select id="selStage" class="excel-select"></select>
                  </td>
                  <td class="excel-td">
                    <select id="selTaskType" class="excel-select"></select>
                  </td>
                  <td class="excel-td">
                    <input type="date" id="inpDueDate" class="excel-input" />
                  </td>
                  <td class="excel-td">
                    <select id="taskResourceSelect" onchange="onAssigneeChange()" class="excel-select font-semibold bg-slate-50"></select>
                  </td>
                  <td class="excel-td text-center font-mono font-semibold text-slate-700" id="cellStartTime">
                    --:--:--
                  </td>
                  <td class="excel-td">
                    <select id="selStatus" class="excel-select font-semibold">
                      <option value="YTS">YTS</option>
                      <option value="R1 WIP">R1 WIP</option>
                      <option value="R1 Sent for fixes">R1 Sent for fixes</option>
                      <option value="R2 Sent for fixes">R2 Sent for fixes</option>
                      <option value="RFD">RFD</option>
                      <option value="Delivered">Delivered</option>
                    </select>
                  </td>
                  <td class="excel-td text-center">
                    <button type="button" id="btnStartTask" onclick="startTask()" disabled
                      class="w-full py-1.5 px-1.5 bg-blue-600 disabled:bg-slate-300 disabled:cursor-not-allowed hover:bg-blue-700 text-white font-semibold rounded text-[11px] transition">
                      Start Task
                    </button>
                    <button type="button" id="btnCompleteTask" onclick="completeActiveTask()"
                      class="hidden w-full py-1.5 px-1.5 bg-emerald-600 hover:bg-emerald-700 text-white font-semibold rounded text-[11px] transition">
                      Save &amp; End
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- Active Timer & Remarks Strip -->
          <div id="runningTaskStrip" class="hidden mt-3 px-4 py-2 rounded-lg bg-blue-50 border border-blue-200 flex flex-wrap items-center justify-between gap-4 text-xs">
            <div class="flex items-center gap-3">
              <span class="px-2.5 py-0.5 rounded-full bg-amber-100 text-amber-800 font-semibold animate-pulse">&#9679; Running</span>
              <span id="runSummaryText" class="font-medium text-slate-800">-</span>
            </div>
            <div class="flex items-center gap-3">
              <input type="text" id="completedRemarksInput" placeholder="Remarks (Optional, e.g., QA passed)" class="px-3 py-1 rounded border border-blue-300 bg-white text-xs w-56" />
              <div class="font-mono font-bold text-base text-blue-700" id="liveTimerDisplay">00:00:00</div>
            </div>
          </div>
        </div>

        <!-- ==================== TEAM OCCUPANCY ==================== -->
        <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex items-center justify-between mb-2.5">
            <div>
              <h3 class="text-sm font-bold text-slate-900">Live Team Occupancy (Occupied vs Idle)</h3>
              <p class="text-[11px] text-slate-500">Shared live status across all 8 team members</p>
            </div>
          </div>
          <div class="w-full overflow-x-auto">
            <table class="w-full border-collapse table-fixed">
              <thead>
                <tr>
                  <th class="excel-th text-left" style="width: 8%;">Assignee</th>
                  <th class="excel-th" style="width: 6.5%;">Role</th>
                  <th class="excel-th" style="width: 6.5%;">Occupancy</th>
                  <th class="excel-th" style="width: 12.5%;">Project Name</th>
                  <th class="excel-th" style="width: 8.5%;">Ebook_ISBN</th>
                  <th class="excel-th" style="width: 12%;">Title Name</th>
                  <th class="excel-th" style="width: 6.5%;">Type</th>
                  <th class="excel-th" style="width: 5.5%;">Total UOM</th>
                  <th class="excel-th" style="width: 5.5%;">Stage</th>
                  <th class="excel-th" style="width: 8.5%;">Task</th>
                  <th class="excel-th" style="width: 7%;">Due Date</th>
                  <th class="excel-th" style="width: 5.5%;">Start</th>
                  <th class="excel-th" style="width: 6%;">Status</th>
                  <th class="excel-th" style="width: 6.5%;">Live Timer</th>
                </tr>
              </thead>
              <tbody id="teamOccupancyTableBody"></tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- ==================== TAB 2: INVENTORY SHEET ==================== -->
      <section id="tab-inventory" class="hidden space-y-4">
        <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-4 mb-4">
            <div>
              <h2 class="text-base font-bold text-slate-900">Production Inventory Sheet</h2>
              <p class="text-xs text-slate-500">Sorted automatically by status order: <strong>YTS &rarr; R1 WIP / WIP &rarr; R1 Sent for fixes &rarr; R2 Sent for fixes &rarr; RFD &rarr; Delivered</strong> (then by Client Due Date).</p>
            </div>
            <div class="flex flex-wrap items-center gap-2">
              <button type="button" onclick="removeExistingDuplicatesNow()" class="px-3 py-2 text-xs font-semibold text-amber-800 bg-amber-100 hover:bg-amber-200 border border-amber-300 rounded-lg">
                Clean Duplicates
              </button>
              <button type="button" onclick="toggleGoogleSheetModal(true)" class="px-3.5 py-2 text-xs font-semibold text-white bg-teal-600 hover:bg-teal-700 rounded-lg shadow-sm">
                Google Sheet Link
              </button>
              <button type="button" onclick="syncSavedGoogleSheet()" class="px-3.5 py-2 text-xs font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-lg shadow-sm">
                &#8635; Sync Google Sheet Now
              </button>
            </div>
          </div>

          <div id="gsheetLinkedBanner" class="hidden mb-4 px-4 py-2.5 rounded-lg bg-teal-50 border border-teal-200 flex flex-wrap items-center justify-between gap-3 text-xs">
            <div class="flex items-center gap-2 text-teal-900">
              <span class="font-bold">&#9679; Connected Google Sheet:</span>
              <span id="gsheetUrlDisplay" class="font-mono truncate max-w-xl">-</span>
            </div>
            <button type="button" onclick="syncSavedGoogleSheet()" class="px-3 py-1 bg-teal-600 hover:bg-teal-700 text-white font-semibold rounded transition">
              &#8635; Sync Sheet Now
            </button>
          </div>

          <div class="grid sm:grid-cols-4 gap-3 mb-4">
            <input type="text" id="invSearch" onkeyup="renderInventoryTable()" placeholder="Search Project, ISBN, Title, QC Status..."
              class="px-3 py-2 rounded-lg border border-slate-300 text-xs" />
            <select id="invProjectFilter" onchange="renderInventoryTable()" class="px-3 py-2 rounded-lg border border-slate-300 text-xs">
              <option value="ALL">All Projects</option>
            </select>
            <select id="invStageFilter" onchange="renderInventoryTable()" class="px-3 py-2 rounded-lg border border-slate-300 text-xs">
              <option value="ALL">All Stages</option>
            </select>
            <select id="invStatusFilter" onchange="syncHeaderStatusFilter(this.value)" class="px-3 py-2 rounded-lg border border-blue-300 bg-blue-50/40 font-semibold text-xs">
              <option value="ALL">Filter: All QC Current Statuses</option>
            </select>
          </div>

          <div class="w-full overflow-x-auto">
            <table class="w-full border-collapse table-fixed">
              <thead>
                <tr>
                  <th class="excel-th" style="width: 8%;">Client Due Date</th>
                  <th class="excel-th" style="width: 14%;">Project Name</th>
                  <th class="excel-th" style="width: 9%;">Ebook_ISBN</th>
                  <th class="excel-th" style="width: 14%;">Title Name</th>
                  <th class="excel-th" style="width: 7%;">Type</th>
                  <th class="excel-th" style="width: 6%;">Total UOM</th>
                  <th class="excel-th" style="width: 6.5%;">Stage</th>
                  <th class="excel-th" style="width: 9.5%;">Task</th>
                  <th class="excel-th" style="width: 8%;">Assignee</th>
                  <th class="excel-th" style="width: 5.5%;">Start</th>
                  <th class="excel-th" style="width: 5.5%;">End</th>
                  <th class="excel-th" style="width: 9.5%;">
                    <div class="flex flex-col items-center gap-1">
                      <span>QC Current Status &#9650;</span>
                      <select id="invColHeaderStatusFilter" onchange="syncTopStatusFilter(this.value)"
                        class="w-full text-[10px] font-medium px-1 py-0.5 rounded border border-slate-400 bg-white text-slate-800">
                        <option value="ALL">All</option>
                      </select>
                    </div>
                  </th>
                </tr>
              </thead>
              <tbody id="inventoryTableBody"></tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- ==================== TAB 3: PROJECT & TASK MASTER ==================== -->
      <section id="tab-projects" class="hidden space-y-4">
        <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-4 mb-4">
            <div>
              <h2 class="text-base font-bold text-slate-900">Project &amp; Task Master Configuration (Admin Only)</h2>
              <p class="text-xs text-slate-500">Changes saved here automatically sync to all team members' logins when Cloud Sync URL is connected.</p>
            </div>
            <div class="flex items-center gap-2">
              <button type="button" onclick="toggleCloudConfigModal(true)" class="px-3.5 py-2 text-xs font-semibold text-indigo-700 bg-indigo-50 hover:bg-indigo-100 border border-indigo-200 rounded-lg">
                Configure Team Cloud Sync URL
              </button>
              <button type="button" onclick="toggleProjectModal(true)" class="px-3.5 py-2 text-xs font-semibold text-white bg-blue-600 hover:bg-blue-700 rounded-lg shadow-sm">
                + Add New Project &amp; Tasks
              </button>
            </div>
          </div>

          <div class="w-full overflow-x-auto">
            <table class="w-full border-collapse text-xs">
              <thead>
                <tr>
                  <th class="excel-th text-left" style="width: 30%;">Project Name</th>
                  <th class="excel-th" style="width: 12%;">1-Shift Target</th>
                  <th class="excel-th text-left" style="width: 46%;">Allowed Tasks (Dropdown Options for this Project)</th>
                  <th class="excel-th" style="width: 12%;">Admin Action</th>
                </tr>
              </thead>
              <tbody id="projectMasterTableBody"></tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- ==================== TAB 4: PRODUCTIVITY REPORTS ==================== -->
      <section id="tab-reports" class="hidden space-y-4">
        <div class="bg-white p-4 rounded-xl border border-slate-200 shadow-sm">
          <div class="flex flex-wrap items-center justify-between gap-4 mb-5">
            <div>
              <h2 class="text-base font-bold text-slate-900">Assignee Productivity Report (Daily / Weekly / Monthly)</h2>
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

              <button type="button" onclick="exportReportExcel()" class="px-3.5 py-2 text-xs font-semibold text-white bg-emerald-600 hover:bg-emerald-700 rounded-lg shadow-sm">
                &darr; Export Report (.xlsx)
              </button>
              <button type="button" onclick="exportReportCsv()" class="px-3.5 py-2 text-xs font-semibold text-slate-700 bg-slate-100 hover:bg-slate-200 border border-slate-300 rounded-lg">
                &darr; Export (.csv)
              </button>
            </div>
          </div>

          <div class="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs text-slate-500 font-semibold uppercase">Tasks Logged</div>
              <div id="repTotalTasks" class="text-2xl font-bold text-slate-900 mt-1">0</div>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs text-slate-500 font-semibold uppercase">Total Pages UOM</div>
              <div id="repTotalPages" class="text-2xl font-bold text-blue-700 mt-1">0</div>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs text-slate-500 font-semibold uppercase">Other UOM (QTI/Assets/Chapters)</div>
              <div id="repTotalAssets" class="text-2xl font-bold text-indigo-700 mt-1">0</div>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="text-xs text-slate-500 font-semibold uppercase">Avg Team Productivity</div>
              <div id="repAvgEff" class="text-2xl font-bold text-emerald-700 mt-1">0%</div>
            </div>
          </div>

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

          <div>
            <h3 class="text-xs font-bold uppercase text-slate-600 mb-3">Detailed Task Start / End Audit Log</h3>
            <div class="w-full overflow-x-auto">
              <table class="w-full border-collapse table-fixed">
                <thead>
                  <tr>
                    <th class="excel-th" style="width: 13%;">Project Name</th>
                    <th class="excel-th" style="width: 8.5%;">Ebook_ISBN</th>
                    <th class="excel-th" style="width: 12%;">Title Name</th>
                    <th class="excel-th" style="width: 6.5%;">Type</th>
                    <th class="excel-th" style="width: 5.5%;">Total UOM</th>
                    <th class="excel-th" style="width: 5.5%;">Stage</th>
                    <th class="excel-th" style="width: 8.5%;">Task</th>
                    <th class="excel-th" style="width: 7.5%;">Due Date</th>
                    <th class="excel-th" style="width: 7.5%;">Assignee</th>
                    <th class="excel-th" style="width: 5.5%;">Start</th>
                    <th class="excel-th" style="width: 5.5%;">End</th>
                    <th class="excel-th" style="width: 7.5%;">Status</th>
                    <th class="excel-th" style="width: 7%;">Efficiency</th>
                  </tr>
                </thead>
                <tbody id="detailedLogBody"></tbody>
              </table>
            </div>
          </div>
        </div>
      </section>
    </main>
  </div>

  <!-- ==================== CLOUD SYNC CONFIGURATION MODAL ==================== -->
  <div id="cloudConfigModal" class="hidden fixed inset-0 bg-slate-900/60 z-50 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-xl w-full p-6 shadow-2xl">
      <div class="flex items-center justify-between mb-3">
        <div>
          <h3 class="text-base font-bold text-slate-900">Team Central Cloud Sync (Google Apps Script URL)</h3>
          <p class="text-xs text-slate-500">Syncs Projects, Tasks, Inventory, Active Timers &amp; Logs across all 8 team systems in real time</p>
        </div>
        <button type="button" onclick="toggleCloudConfigModal(false)" class="text-slate-400 hover:text-slate-700 text-lg font-bold">&times;</button>
      </div>

      <form onsubmit="handleSaveCloudUrl(event)" class="space-y-3 text-xs">
        <div>
          <label class="block font-semibold text-slate-700 mb-1">Google Apps Script Web App URL</label>
          <input type="url" id="cloudScriptUrlInput" required
            placeholder="https://script.google.com/macros/s/AKfycb.../exec"
            class="w-full px-3 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-indigo-500 outline-none text-xs font-mono" />
        </div>
        <div id="cloudTestStatus" class="hidden text-xs p-2.5 rounded-lg"></div>
        <div class="pt-2 flex justify-end gap-2">
          <button type="button" onclick="toggleCloudConfigModal(false)" class="px-4 py-2 rounded-lg border border-slate-300 text-slate-600 font-semibold">Cancel</button>
          <button type="submit" id="btnSaveCloudUrl" class="px-5 py-2 rounded-lg bg-indigo-600 text-white font-semibold hover:bg-indigo-700">
            Connect &amp; Sync All Systems
          </button>
        </div>
      </form>
    </div>
  </div>

  <!-- ==================== LOGOUT CONFIRMATION MODAL ==================== -->
  <div id="logoutConfirmModal" class="hidden fixed inset-0 bg-slate-900/60 z-50 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-sm w-full p-6 shadow-2xl text-center">
      <div class="w-12 h-12 rounded-full bg-amber-100 text-amber-600 flex items-center justify-center mx-auto mb-3 text-xl font-bold">?</div>
      <h3 class="text-base font-bold text-slate-900 mb-1">Confirm Logout</h3>
      <p class="text-xs text-slate-600 mb-5">Are you sure you want to logout from <strong id="logoutUserLabel">your account</strong>?</p>
      <div class="grid grid-cols-2 gap-3">
        <button type="button" onclick="closeLogoutConfirm()" class="py-2 px-4 rounded-lg border border-slate-300 text-slate-700 font-semibold text-xs hover:bg-slate-100 transition">
          NO (Stay Logged In)
        </button>
        <button type="button" onclick="confirmLogoutYes()" class="py-2 px-4 rounded-lg bg-red-600 hover:bg-red-700 text-white font-semibold text-xs shadow transition">
          YES (Logout)
        </button>
      </div>
    </div>
  </div>

  <!-- ==================== GOOGLE SHEET LINK IMPORT MODAL ==================== -->
  <div id="googleSheetModal" class="hidden fixed inset-0 bg-slate-900/60 z-50 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-xl w-full p-6 shadow-2xl">
      <div class="flex items-center justify-between mb-3">
        <div>
          <h3 class="text-base font-bold text-slate-900">Sync Inventory from Google Sheet Link</h3>
          <p class="text-xs text-slate-500">Duplicate-free Upsert Sync: Updates existing rows &amp; adds only new rows</p>
        </div>
        <button type="button" onclick="toggleGoogleSheetModal(false)" class="text-slate-400 hover:text-slate-700 text-lg font-bold">&times;</button>
      </div>

      <div class="p-3 rounded-lg bg-slate-50 border border-slate-200 text-[11px] text-slate-600 mb-4 space-y-1">
        <div><strong>Google Sheet Columns Supported:</strong></div>
        <div>&bull; Automatically maps <code>Project Name</code>, <code>Ebook_ISBN</code>, <code>Title Name</code>, <code>Type</code>, <code>Total UOM</code>, <code>Stage</code>, <code>Task</code>, <code>Client Due Date</code>, and <strong><code>QC Current Status</code></strong>.</div>
      </div>

      <form onsubmit="handleGoogleSheetImport(event)" class="space-y-3 text-xs">
        <div>
          <label class="block font-semibold text-slate-700 mb-1">Paste Google Sheet URL</label>
          <input type="url" id="gsheetUrlInput" required
            placeholder="https://docs.google.com/spreadsheets/d/..."
            class="w-full px-3 py-2.5 rounded-lg border border-slate-300 focus:ring-2 focus:ring-teal-500 outline-none text-xs" />
        </div>
        <div class="flex items-center gap-2">
          <input type="checkbox" id="gsheetReplaceExisting" checked class="rounded border-slate-300" />
          <label for="gsheetReplaceExisting" class="text-slate-600">Remove deleted sheet rows (Keep only rows present in Google Sheet + active WIP tasks)</label>
        </div>
        <div id="gsheetStatusMsg" class="hidden text-xs p-2.5 rounded-lg"></div>
        <div class="pt-2 flex justify-end gap-2">
          <button type="button" onclick="toggleGoogleSheetModal(false)" class="px-4 py-2 rounded-lg border border-slate-300 text-slate-600 font-semibold">Cancel</button>
          <button type="submit" id="btnFetchGsheet" class="px-5 py-2 rounded-lg bg-teal-600 text-white font-semibold hover:bg-teal-700">
            Fetch &amp; Sync Inventory
          </button>
        </div>
      </form>
    </div>
  </div>

  <!-- ==================== MODAL: ADMIN EDIT / ADD PROJECT & TASKS ==================== -->
  <div id="projectMasterModal" class="hidden fixed inset-0 bg-slate-900/60 z-50 flex items-center justify-center p-4">
    <div class="bg-white rounded-2xl max-w-lg w-full p-6 shadow-2xl">
      <div class="flex items-center justify-between mb-4">
        <h3 id="projModalTitle" class="text-base font-bold text-slate-900">Configure Project &amp; Allowed Tasks (Admin)</h3>
        <button type="button" onclick="toggleProjectModal(false)" class="text-slate-400 hover:text-slate-700 text-lg font-bold">&times;</button>
      </div>
      <form onsubmit="handleSaveProjectMaster(event)" class="space-y-3 text-xs">
        <div>
          <label class="block font-semibold text-slate-700 mb-1">Project Name</label>
          <input type="text" id="pmName" placeholder="e.g., P16335375_Haremi Ltd : Haremi_FL_ePub_Remediation" required class="w-full px-3 py-2 rounded-lg border border-slate-300" />
        </div>
        <div>
          <label class="block font-semibold text-slate-700 mb-1">1-Shift Benchmark Target (UOM / 8 Hrs)</label>
          <input type="number" id="pmTarget" min="1" value="100" required class="w-full px-3 py-2 rounded-lg border border-slate-300" />
        </div>
        <div>
          <label class="block font-semibold text-slate-700 mb-1">Allowed Tasks for this Project (One Task per line)</label>
          <textarea id="pmTasks" rows="7" required
            placeholder="All Task&#10;Pagination&#10;TOC (Content & Navigation)&#10;CCA&#10;Alt text&#10;Audio (If Applicable)&#10;Accessibility (NVDA)"
            class="w-full p-3 rounded-lg border border-slate-300 text-xs focus:ring-2 focus:ring-blue-500 outline-none"></textarea>
        </div>
        <div class="pt-2 flex justify-end gap-2">
          <button type="button" onclick="toggleProjectModal(false)" class="px-4 py-2 rounded-lg border border-slate-300 text-slate-600 font-semibold">Cancel</button>
          <button type="submit" id="btnSaveProjectMaster" class="px-4 py-2 rounded-lg bg-blue-600 text-white font-semibold hover:bg-blue-700">Save Project Configuration</button>
        </div>
      </form>
    </div>
  </div>

  <!-- ==================== CORE APPLICATION LOGIC ==================== -->
  <script>
    const DEFAULT_CLOUD_SYNC_URL = "https://script.google.com/macros/s/AKfycbzuyxvZ-oVtBYMQCf0MLCRJeYGBpqobtr9YHblDCroxK8mCnsJS7oNQJsffCsSanOlEVA/exec";

    const TYPE_OPTIONS = [
      "Pages", "Slides", "Chapters", "Questions", "Assets - Audio/Video",
      "Assets - Audio", "Assets - Video", "Assets - Spreadsheets", "Corrections", "Activities"
    ];

    const STAGE_OPTIONS = ["Alpha", "Beta", "Gold", "Alpha Update"];

    const QC_STATUS_ORDER = [
      "YTS",
      "R1 WIP",
      "R1 Sent for fixes",
      "R2 Sent for fixes",
      "RFD",
      "Delivered"
    ];

    function getStatusSortRank(statusStr) {
      const s = (statusStr || "").trim().toLowerCase();
      if (s === "yts" || s === "yet to start") return 1;
      if (s === "r1 wip" || s === "wip" || s === "in progress") return 2;
      if (s === "r1 sent for fixes") return 3;
      if (s === "r2 sent for fixes") return 4;
      if (s === "rfd") return 5;
      if (s === "delivered" || s === "completed") return 6;
      return 7;
    }

    function sortInventoryByWorkflowAndDueDate(list) {
      return [...list].sort((a, b) => {
        const rankA = getStatusSortRank(a.status);
        const rankB = getStatusSortRank(b.status);
        if (rankA !== rankB) return rankA - rankB;
        const da = a.dueDate || "9999-12-31";
        const db = b.dueDate || "9999-12-31";
        return da.localeCompare(db);
      });
    }

    const MASTER_STORAGE_KEY = "dt_ebook_project_master_permanent";
    const INV_STORAGE_KEY = "dt_ebook_inventory_permanent";
    const ACTIVE_STORAGE_KEY = "dt_ebook_active_permanent";
    const LOGS_STORAGE_KEY = "dt_ebook_logs_permanent";
    const CLOUD_URL_STORAGE_KEY = "dt_ebook_cloud_script_url";

    const DEFAULT_PROJECT_MASTER = {
      "P16335375_Haremi Ltd : Haremi_FL_ePub_Remediation": {
        target: 80,
        tasks: [
          "All Task",
          "Pagination",
          "TOC (Content & Navigation)",
          "CCA",
          "Alt text",
          "Audio (If Applicable)",
          "Accessibility (NVDA)"
        ]
      },
      "P27335887_Canadian_Scholars_QTI_Oct2026": {
        target: 100,
        tasks: [
          "All Task",
          "Canvas",
          "Blackboard",
          "Brightspace",
          "Moodle"
        ]
      },
      "P27335773_MHE_NA_B-Print_GK-G5_SC_FPL": {
        target: 150,
        tasks: [
          "All Task",
          "Pagination",
          "TOC (Content & Navigation)",
          "Image Popup",
          "Meta data"
        ]
      },
      "P27335912_MHE_DL_FPL_eBook_CA_NA": {
        target: 150,
        tasks: [
          "All Task",
          "Pagination",
          "TOC (Content & Navigation)",
          "Image Popup",
          "Meta data"
        ]
      },
      "P27335904_BH365_50Stars_Reading_Order": {
        target: 350,
        tasks: [
          "All Task",
          "Accessibility(NVDA)"
        ]
      }
    };

    const ASSIGNEE_LIST = [
      "Mathiyazhagan", "Sridharshan", "Nusrath", "Sharmila",
      "Rasiga", "Suguna", "Divya", "Delith"
    ];

    const USERS = {
      "ADMIN": { key: "ADMIN", name: "Mathiyazhagan", role: "Team Lead (Admin)", pin: "1234" },
      "MATHIYAZHAGAN": { key: "ADMIN", name: "Mathiyazhagan", role: "Team Lead (Admin)", pin: "1234" },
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

    const DEFAULT_INVENTORY = [
      { id: "INV-05", project: "P27335904_BH365_50Stars_Reading_Order", isbn: "978-0-544-77210", title: "BH365 50 Stars Anthology", type: "Pages", uom: 420, stage: "Gold", task: "Accessibility(NVDA)", dueDate: "2026-12-05", assignee: "", startTime: "", endTime: "", target: 350, status: "YTS" },
      { id: "INV-01", project: "P16335375_Haremi Ltd : Haremi_FL_ePub_Remediation", isbn: "978-1-789-44112", title: "Florida Science Grade 6 WCAG", type: "Pages", uom: 208, stage: "Alpha", task: "Pagination", dueDate: "2026-12-06", assignee: "", startTime: "", endTime: "", target: 80, status: "YTS" },
      { id: "INV-02", project: "P27335887_Canadian_Scholars_QTI_Oct2026", isbn: "978-1-773-38101", title: "Canadian Scholars Sociology QTI Pack", type: "Questions", uom: 120, stage: "Alpha", task: "Canvas", dueDate: "2026-12-07", assignee: "", startTime: "", endTime: "", target: 100, status: "YTS" },
      { id: "INV-03", project: "P27335773_MHE_NA_B-Print_GK-G5_SC_FPL", isbn: "978-0-076-88201", title: "MHE GK-G5 Science Print-to-FPL", type: "Pages", uom: 320, stage: "Alpha", task: "Pagination", dueDate: "2026-12-08", assignee: "", startTime: "", endTime: "", target: 150, status: "YTS" },
      { id: "INV-04", project: "P27335912_MHE_DL_FPL_eBook_CA_NA", isbn: "978-0-076-99105", title: "MHE DL FPL eBook CA/NA Grade 4", type: "Pages", uom: 280, stage: "Beta", task: "Image Popup", dueDate: "2026-12-09", assignee: "", startTime: "", endTime: "", target: 150, status: "YTS" }
    ];

    // ==================== DEDUPLICATION ENGINE ====================
    function makeRowKey(item) {
      return [
        (item.project || "").trim().toLowerCase(),
        (item.isbn || "").trim().toLowerCase(),
        (item.title || "").trim().toLowerCase(),
        (item.stage || "").trim().toLowerCase(),
        (item.task || "").trim().toLowerCase()
      ].join("||");
    }

    function deduplicateInventoryList(list) {
      const seen = new Map();
      for (const item of list) {
        const key = makeRowKey(item);
        if (!seen.has(key)) {
          seen.set(key, item);
        } else {
          const existing = seen.get(key);
          const existingRank = getStatusSortRank(existing.status);
          const currentRank = getStatusSortRank(item.status);
          if (existingRank === 1 && currentRank > 1) {
            seen.set(key, item);
          }
        }
      }
      return Array.from(seen.values());
    }

    // ==================== CLOUD SYNC ENGINE ====================
    let isSyncing = false;
    let lastCloudTimestamp = 0;
    let cloudPullLockUntil = 0;

    function getCloudUrl() {
      if (DEFAULT_CLOUD_SYNC_URL && DEFAULT_CLOUD_SYNC_URL.startsWith("http")) {
        localStorage.setItem(CLOUD_URL_STORAGE_KEY, DEFAULT_CLOUD_SYNC_URL);
        return DEFAULT_CLOUD_SYNC_URL;
      }
      const urlParam = new URLSearchParams(window.location.search).get("cloud");
      if (urlParam && urlParam.startsWith("http")) {
        localStorage.setItem(CLOUD_URL_STORAGE_KEY, urlParam);
        return urlParam;
      }
      return localStorage.getItem(CLOUD_URL_STORAGE_KEY) || "";
    }

    function updateCloudIndicator(stateText, isConnected) {
      const ind = document.getElementById("cloudStatusIndicator");
      const badge = document.getElementById("loginSyncBadge");
      if (ind) {
        ind.innerHTML = stateText;
        ind.className = isConnected ? "text-emerald-600 font-semibold" : "text-amber-600 font-medium";
      }
      if (badge) {
        badge.innerHTML = isConnected ? "&#9679; Cloud Sync Connected" : "Local Storage Mode";
        badge.className = isConnected ? "text-[11px] font-semibold text-emerald-600" : "text-[11px] font-medium text-slate-400";
      }
    }

    async function pushStateToCloud() {
      const url = getCloudUrl();
      if (!url) return false;
      try {
        isSyncing = true;
        cloudPullLockUntil = Date.now() + 15000;
        updateCloudIndicator("&#9679; Saving to Cloud...", true);
        lastCloudTimestamp = Date.now();
        const payload = {
          action: "saveAll",
          updatedAt: lastCloudTimestamp,
          projectMaster: getProjectMaster(),
          inventory: getInventory(),
          activeTasks: getActiveTasks(),
          logs: getLogs()
        };

        await fetch(url, {
          method: "POST",
          mode: "no-cors",
          headers: { "Content-Type": "text/plain;charset=utf-8" },
          body: JSON.stringify(payload)
        });

        updateCloudIndicator(`&#9679; Cloud Synced (${new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })})`, true);
        return true;
      } catch (e) {
        console.error("Cloud Push Error:", e);
        updateCloudIndicator("&#9679; Cloud Push Error (Check URL)", false);
        return false;
      } finally {
        isSyncing = false;
      }
    }

    async function pullStateFromCloud(forceRefreshUI = false) {
      const url = getCloudUrl();
      if (!url) {
        updateCloudIndicator("&#9679; Local Mode", false);
        return false;
      }
      if (isSyncing || Date.now() < cloudPullLockUntil) return false;
      try {
        const resp = await fetch(`${url}?action=get&t=${Date.now()}`);
        if (!resp.ok) throw new Error("Fetch failed");
        const cloudData = await resp.json();
        if (cloudData && cloudData.updatedAt && cloudData.updatedAt > lastCloudTimestamp) {
          lastCloudTimestamp = cloudData.updatedAt;
          if (cloudData.projectMaster && Object.keys(cloudData.projectMaster).length > 0) {
            localStorage.setItem(MASTER_STORAGE_KEY, JSON.stringify(cloudData.projectMaster));
          }
          if (cloudData.inventory && cloudData.inventory.length > 0) {
            const cleanCloudInv = sortInventoryByWorkflowAndDueDate(deduplicateInventoryList(cloudData.inventory));
            localStorage.setItem(INV_STORAGE_KEY, JSON.stringify(cleanCloudInv));
          }
          if (cloudData.activeTasks) {
            localStorage.setItem(ACTIVE_STORAGE_KEY, JSON.stringify(cloudData.activeTasks));
          }
          if (cloudData.logs) {
            localStorage.setItem(LOGS_STORAGE_KEY, JSON.stringify(cloudData.logs));
          }
          if (forceRefreshUI && window.currentUser) {
            window.refreshAllViews(true);
          }
        }
        updateCloudIndicator(`&#9679; Cloud Live (${new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })})`, true);
        return true;
      } catch (e) {
        updateCloudIndicator("&#9679; Cloud Sync Connected (Standby)", true);
        return false;
      }
    }

    async function manualCloudPull() {
      const url = getCloudUrl();
      if (!url) {
        if (isAdmin()) {
          toggleCloudConfigModal(true);
        } else {
          alert("Team Cloud Sync URL is not configured yet. Ask Mathiyazhagan (Admin) to configure it.");
        }
        return;
      }
      cloudPullLockUntil = 0;
      lastCloudTimestamp = 0;
      const ok = await pullStateFromCloud(true);
      if (ok) alert("Synced latest Projects, Tasks, Inventory & Live Occupancy from Cloud!");
    }

    function toggleCloudConfigModal(show) {
      if (!isAdmin()) return;
      document.getElementById("cloudConfigModal").classList.toggle("hidden", !show);
      document.getElementById("cloudTestStatus").classList.add("hidden");
      if (show) {
        document.getElementById("cloudScriptUrlInput").value = getCloudUrl();
      }
    }

    async function handleSaveCloudUrl(e) {
      e.preventDefault();
      if (!isAdmin()) return;
      const url = document.getElementById("cloudScriptUrlInput").value.trim();
      const statusEl = document.getElementById("cloudTestStatus");
      const btn = document.getElementById("btnSaveCloudUrl");

      btn.disabled = true;
      btn.textContent = "Connecting...";
      statusEl.classList.add("hidden");

      try {
        localStorage.setItem(CLOUD_URL_STORAGE_KEY, url);
        const ok = await pushStateToCloud();
        if (!ok) throw new Error("Unable to push to Google Apps Script URL.");
        toggleCloudConfigModal(false);
        alert("Cloud Sync URL saved & pushed to Google Sheet!");
      } catch (err) {
        statusEl.textContent = "Error: " + err.message;
        statusEl.className = "text-xs p-2.5 rounded-lg bg-red-50 text-red-700 border border-red-200";
        statusEl.classList.remove("hidden");
      } finally {
        btn.disabled = false;
        btn.textContent = "Connect & Sync All Systems";
      }
    }

    // ==================== STORAGE HELPERS ====================
    function migrateIfNeeded(permKey, legacyKeys, fallbackData, isSortedList) {
      let raw = localStorage.getItem(permKey);
      if (!raw) {
        for (const lk of legacyKeys) {
          const old = localStorage.getItem(lk);
          if (old) {
            raw = old;
            localStorage.setItem(permKey, old);
            break;
          }
        }
      }
      if (!raw) {
        const initial = isSortedList ? sortInventoryByWorkflowAndDueDate(fallbackData) : fallbackData;
        localStorage.setItem(permKey, JSON.stringify(initial));
        return initial;
      }
      const parsed = JSON.parse(raw);
      return isSortedList ? sortInventoryByWorkflowAndDueDate(parsed) : parsed;
    }

    function getProjectMaster() {
      const pm = migrateIfNeeded(MASTER_STORAGE_KEY, ["dt_ebook_pm_v4", "dt_ebook_pm_v3", "dt_ebook_pm_v2"], DEFAULT_PROJECT_MASTER, false);
      let changed = false;
      Object.keys(pm).forEach(p => {
        if (pm[p] && Array.isArray(pm[p].tasks) && !pm[p].tasks.includes("All Task")) {
          pm[p].tasks.unshift("All Task");
          changed = true;
        }
      });
      if (changed) localStorage.setItem(MASTER_STORAGE_KEY, JSON.stringify(pm));
      return pm;
    }

    async function saveProjectMaster(data) {
      localStorage.setItem(MASTER_STORAGE_KEY, JSON.stringify(data));
      const url = getCloudUrl();
      if (!url) return false;

      try {
        isSyncing = true;
        cloudPullLockUntil = Date.now() + 15000;
        lastCloudTimestamp = Date.now();
        const pmJson = JSON.stringify(data);
        const resp = await fetch(
          `${url}?action=savePM&updatedAt=${lastCloudTimestamp}&pm=${encodeURIComponent(pmJson)}&t=${Date.now()}`
        );
        if (!resp.ok) throw new Error("Save failed");
        const resJson = await resp.json();
        updateCloudIndicator(`&#9679; Cloud Synced (${new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })})`, true);
        return resJson && resJson.status === "ok";
      } catch (e) {
        console.error("Project Master Sync Error:", e);
        return false;
      } finally {
        isSyncing = false;
      }
    }

    function getInventory() {
      return migrateIfNeeded(INV_STORAGE_KEY, ["dt_ebook_inv_v4", "dt_ebook_inv_v3", "dt_ebook_inv_v2"], DEFAULT_INVENTORY, true);
    }

    function saveInventory(data) {
      const cleaned = deduplicateInventoryList(data);
      const sorted = sortInventoryByWorkflowAndDueDate(cleaned);
      localStorage.setItem(INV_STORAGE_KEY, JSON.stringify(sorted));
      return pushStateToCloud();
    }

    function getActiveTasks() {
      return migrateIfNeeded(ACTIVE_STORAGE_KEY, ["dt_ebook_active_v4", "dt_ebook_active_v3", "dt_ebook_active_v2"], {}, false);
    }

    function saveActiveTasks(data) {
      localStorage.setItem(ACTIVE_STORAGE_KEY, JSON.stringify(data));
      return pushStateToCloud();
    }

    function getLogs() {
      return migrateIfNeeded(LOGS_STORAGE_KEY, ["dt_ebook_logs_v4", "dt_ebook_logs_v3", "dt_ebook_logs_v2"], [], false);
    }

    function saveLogs(data) {
      localStorage.setItem(LOGS_STORAGE_KEY, JSON.stringify(data));
      return pushStateToCloud();
    }

    window.currentUser = null;
    let currentReportPeriod = "daily";
    let chartInstance = null;

    function isAdmin() {
      return window.currentUser && window.currentUser.key === "ADMIN";
    }

    let pollCounter = 0;
    setInterval(() => {
      const now = new Date();
      const clockEl = document.getElementById("liveClock");
      if (clockEl) clockEl.textContent = now.toLocaleTimeString();

      if (window.currentUser) {
        updateLiveTimerDisplay();
        renderOccupancyTable();
        pollCounter++;
        if (pollCounter >= 10 && !isSyncing) {
          pollCounter = 0;
          pullStateFromCloud(true);
        }
      }
    }, 1000);

    function handleLogin(e) {
      if (e) e.preventDefault();
      const rawInput = document.getElementById("loginUser").value.trim().toUpperCase();
      const pin = document.getElementById("loginPass").value.trim();
      doLogin(rawInput, pin);
    }

    async function doLogin(uid, pin) {
      const errEl = document.getElementById("loginError");
      const user = USERS[uid];
      if (!user || user.pin !== pin) {
        errEl.textContent = "Invalid Assignee Name/ID or PIN. Please check your credentials.";
        errEl.classList.remove("hidden");
        return;
      }

      errEl.classList.add("hidden");
      window.currentUser = user;
      localStorage.setItem("dt_ebook_persisted_user", JSON.stringify(user));

      lastCloudTimestamp = 0;
      await pullStateFromCloud(false);
      initAppShell();
    }

    function openLogoutConfirm() {
      if (!window.currentUser) return;
      document.getElementById("logoutUserLabel").textContent = window.currentUser.name;
      document.getElementById("logoutConfirmModal").classList.remove("hidden");
    }

    function closeLogoutConfirm() {
      document.getElementById("logoutConfirmModal").classList.add("hidden");
    }

    function confirmLogoutYes() {
      closeLogoutConfirm();
      window.currentUser = null;
      localStorage.removeItem("dt_ebook_persisted_user");
      document.getElementById("appShell").classList.add("hidden");
      document.getElementById("loginScreen").classList.remove("hidden");
    }

    function populateStaticDropdowns() {
      ["selType"].forEach(id => {
        const el = document.getElementById(id);
        el.innerHTML = "";
        TYPE_OPTIONS.forEach(tp => el.innerHTML += `<option value="${tp}">${tp}</option>`);
      });

      ["selStage"].forEach(id => {
        const el = document.getElementById(id);
        el.innerHTML = "";
        STAGE_OPTIONS.forEach(s => el.innerHTML += `<option value="${s}">${s}</option>`);
      });

      const invStageFilter = document.getElementById("invStageFilter");
      invStageFilter.innerHTML = `<option value="ALL">All Stages</option>`;
      STAGE_OPTIONS.forEach(s => invStageFilter.innerHTML += `<option value="${s}">${s}</option>`);
    }

    function isYtsStatus(statusStr) {
      const s = (statusStr || "").trim().toLowerCase();
      return s === "yts" || s === "yet to start";
    }

    function isAllTaskName(taskName) {
      return (taskName || "").trim().toLowerCase() === "all task";
    }

    function getTitleTaskLockState(project, isbn, title) {
      const takenTasks = new Set();
      let allTaskLocked = false;
      const pNorm = (project || "").trim().toLowerCase();
      const iNorm = (isbn || "").trim().toLowerCase();
      const tNorm = (title || "").trim().toLowerCase();

      const activeTasks = getActiveTasks();
      Object.values(activeTasks).forEach(t => {
        if ((t.project || "").trim().toLowerCase() === pNorm &&
            (t.isbn || "").trim().toLowerCase() === iNorm &&
            (t.title || "").trim().toLowerCase() === tNorm &&
            t.task) {
          if (isAllTaskName(t.task)) {
            allTaskLocked = true;
          } else {
            takenTasks.add(t.task.trim().toLowerCase());
          }
        }
      });

      const inv = getInventory();
      inv.forEach(item => {
        if ((item.project || "").trim().toLowerCase() === pNorm &&
            (item.isbn || "").trim().toLowerCase() === iNorm &&
            (item.title || "").trim().toLowerCase() === tNorm) {
          if (!isYtsStatus(item.status) && item.task) {
            if (isAllTaskName(item.task)) {
              allTaskLocked = true;
            } else {
              takenTasks.add(item.task.trim().toLowerCase());
            }
          }
        }
      });

      return { allTaskLocked, takenTasks };
    }

    function isTitleEligibleForWorkspace(item) {
      if (!isYtsStatus(item.status)) return false;

      const state = getTitleTaskLockState(item.project, item.isbn, item.title);
      if (state.allTaskLocked) return false;

      const pm = getProjectMaster();
      const matchedKey = Object.keys(pm).find(k => k.trim().toLowerCase() === (item.project || "").trim().toLowerCase());
      const allProjectTasks = (matchedKey && pm[matchedKey].tasks) ? pm[matchedKey].tasks : ["All Task", "Pagination"];

      const available = allProjectTasks.filter(t => {
        if (isAllTaskName(t)) return state.takenTasks.size === 0;
        return !state.takenTasks.has(t.trim().toLowerCase());
      });
      return available.length > 0;
    }

    function populateTaskDropdownForProject(projectName, selectElementId, selectedTaskValue, lockState) {
      const pm = getProjectMaster();
      const el = document.getElementById(selectElementId);
      el.innerHTML = "";
      const matchedKey = Object.keys(pm).find(k => k.trim().toLowerCase() === (projectName || "").trim().toLowerCase());
      let tasks = (matchedKey && pm[matchedKey].tasks) ? [...pm[matchedKey].tasks] : ["All Task", "Pagination"];

      if (selectedTaskValue && !tasks.includes(selectedTaskValue)) {
        tasks.unshift(selectedTaskValue);
      }

      if (lockState) {
        if (lockState.allTaskLocked) {
          tasks = [];
        } else if (lockState.takenTasks && lockState.takenTasks.size > 0) {
          tasks = tasks.filter(t => !isAllTaskName(t) && !lockState.takenTasks.has(t.trim().toLowerCase()));
        }
      }

      if (tasks.length === 0) {
        el.innerHTML = `<option value="">-- No Tasks Available --</option>`;
        return false;
      }

      tasks.forEach(t => {
        const opt = document.createElement("option");
        opt.value = t;
        opt.textContent = t;
        el.appendChild(opt);
      });

      if (selectedTaskValue && tasks.includes(selectedTaskValue)) {
        el.value = selectedTaskValue;
      }
      return true;
    }

    function initAppShell() {
      document.getElementById("loginScreen").classList.add("hidden");
      document.getElementById("appShell").classList.remove("hidden");
      document.getElementById("currentUserName").textContent = window.currentUser.name;
      document.getElementById("currentUserRole").textContent = window.currentUser.role;

      const adminOnlyDesktop = ["tabBtn-inventory", "tabBtn-projects", "tabBtn-reports", "btnCloudSetup"];
      const adminOnlyMobile = ["mobBtn-inventory", "mobBtn-projects", "mobBtn-reports"];

      if (isAdmin()) {
        adminOnlyDesktop.forEach(id => document.getElementById(id).classList.remove("hidden"));
        adminOnlyMobile.forEach(id => document.getElementById(id).classList.remove("hidden"));
      } else {
        adminOnlyDesktop.forEach(id => document.getElementById(id).classList.add("hidden"));
        adminOnlyMobile.forEach(id => document.getElementById(id).classList.add("hidden"));
        switchTab("workspace");
      }

      populateStaticDropdowns();

      const resSel = document.getElementById("taskResourceSelect");
      resSel.innerHTML = "";
      ASSIGNEE_LIST.forEach(name => {
        const opt = document.createElement("option");
        opt.value = name;
        opt.textContent = name;
        resSel.appendChild(opt);
      });

      if (!isAdmin()) {
        resSel.value = window.currentUser.name;
        resSel.disabled = true;
      } else {
        resSel.value = "Mathiyazhagan";
        resSel.disabled = false;
      }

      const repFilter = document.getElementById("repResourceFilter");
      repFilter.innerHTML = `<option value="ALL">All Assignees</option>`;
      ASSIGNEE_LIST.forEach(name => {
        const opt = document.createElement("option");
        opt.value = name;
        opt.textContent = name;
        repFilter.appendChild(opt);
      });

      const savedUrl = localStorage.getItem("dt_ebook_gsheet_url");
      if (savedUrl) {
        document.getElementById("gsheetLinkedBanner").classList.remove("hidden");
        document.getElementById("gsheetUrlDisplay").textContent = savedUrl;
        document.getElementById("gsheetUrlInput").value = savedUrl;
      }

      window.refreshAllViews();
    }

    function onAssigneeChange() {
      checkRunningTaskUI();
    }

    window.refreshAllViews = function (preserveSelections = false) {
      populateProjectDropdowns(preserveSelections);
      checkRunningTaskUI();
      renderOccupancyTable();
      renderInventoryTable();
      renderProjectMasterTable();
      renderReports();
    };

    function switchTab(tabName) {
      if (!isAdmin() && tabName !== "workspace") {
        tabName = "workspace";
      }
      ["workspace", "inventory", "projects", "reports"].forEach(t => {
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

    function getStatusBadgeClass(st) {
      const lower = (st || "").trim().toLowerCase();
      if (lower === "delivered" || lower === "completed" || lower === "complete") return "badge-completed";
      if (lower === "rfd") return "badge-rfd";
      if (lower === "r1 sent for fixes" || lower === "r2 sent for fixes") return "badge-fixes";
      if (lower === "r1 wip" || lower === "wip" || lower === "in progress") return "badge-inprogress";
      if (lower === "yts" || lower === "yet to start") return "badge-yts";
      if (lower === "hold" || lower === "on hold") return "badge-hold";
      if (lower === "rejected" || lower === "reject") return "badge-rejected";
      return "bg-slate-100 text-slate-700";
    }

    function populateProjectDropdowns(preserveSelections = false) {
      const pm = getProjectMaster();
      const inv = getInventory();

      const allProjects = [...new Set([...Object.keys(pm), ...inv.map(i => i.project)])];

      const ytsWorkspaceProjects = [...new Set(
        inv.filter(i => isTitleEligibleForWorkspace(i)).map(i => i.project)
      )];

      const selProj = document.getElementById("selProject");
      const prevVal = selProj.value;
      selProj.innerHTML = `<option value="">-- Project (YTS Only) --</option>`;
      ytsWorkspaceProjects.forEach(p => {
        const opt = document.createElement("option");
        opt.value = p;
        opt.textContent = p;
        selProj.appendChild(opt);
      });
      if (ytsWorkspaceProjects.includes(prevVal)) selProj.value = prevVal;

      const invProjFilter = document.getElementById("invProjectFilter");
      const prevFilter = invProjFilter.value;
      invProjFilter.innerHTML = `<option value="ALL">All Projects</option>`;
      allProjects.forEach(p => {
        const opt = document.createElement("option");
        opt.value = p;
        opt.textContent = p;
        invProjFilter.appendChild(opt);
      });
      if (prevFilter) invProjFilter.value = prevFilter;

      const invStatusFilter = document.getElementById("invStatusFilter");
      const colHeaderFilter = document.getElementById("invColHeaderStatusFilter");
      const prevStat = invStatusFilter.value;

      const rawStatuses = [...new Set(inv.map(i => (i.status || "").trim()).filter(Boolean))];
      const orderedStatuses = rawStatuses.sort((a, b) => getStatusSortRank(a) - getStatusSortRank(b));

      invStatusFilter.innerHTML = `<option value="ALL">All QC Statuses (${inv.length})</option>`;
      colHeaderFilter.innerHTML = `<option value="ALL">All (${inv.length})</option>`;

      orderedStatuses.forEach(st => {
        const count = inv.filter(i => (i.status || "").trim() === st).length;
        const opt1 = document.createElement("option");
        opt1.value = st;
        opt1.textContent = `${st} (${count})`;
        invStatusFilter.appendChild(opt1);

        const opt2 = document.createElement("option");
        opt2.value = st;
        opt2.textContent = `${st} (${count})`;
        colHeaderFilter.appendChild(opt2);
      });

      if (prevStat && (prevStat === "ALL" || orderedStatuses.includes(prevStat))) {
        invStatusFilter.value = prevStat;
        colHeaderFilter.value = prevStat;
      }
    }

    function syncHeaderStatusFilter(val) {
      document.getElementById("invColHeaderStatusFilter").value = val;
      renderInventoryTable();
    }

    function syncTopStatusFilter(val) {
      document.getElementById("invStatusFilter").value = val;
      renderInventoryTable();
    }

    function onProjectChange() {
      const proj = document.getElementById("selProject").value;
      const selIsbn = document.getElementById("selIsbn");
      const selTitle = document.getElementById("selTitleItem");
      selIsbn.innerHTML = `<option value="">-- ISBN --</option>`;
      selTitle.innerHTML = `<option value="">-- Title --</option>`;
      document.getElementById("inpTotalUom").value = "";
      document.getElementById("inpDueDate").value = "";
      document.getElementById("infoTargetInline").textContent = "-";
      document.getElementById("btnStartTask").disabled = true;

      if (!proj) return;

      populateTaskDropdownForProject(proj, "selTaskType", null, null);

      const pm = getProjectMaster();
      const matchedKey = Object.keys(pm).find(k => k.trim().toLowerCase() === proj.trim().toLowerCase());
      if (matchedKey && pm[matchedKey]) {
        document.getElementById("infoTargetInline").textContent = `${pm[matchedKey].target} / shift`;
      }

      const inv = getInventory().filter(i => (i.project || "").trim() === proj.trim() && isTitleEligibleForWorkspace(i));
      const isbns = [...new Set(inv.map(i => i.isbn))];
      isbns.forEach(isbn => {
        const earliest = inv.find(x => x.isbn === isbn);
        const opt = document.createElement("option");
        opt.value = isbn;
        opt.textContent = earliest && earliest.dueDate ? `${isbn} (Due: ${earliest.dueDate})` : isbn;
        selIsbn.appendChild(opt);
      });
    }

    function onIsbnChange() {
      const proj = document.getElementById("selProject").value;
      const isbn = document.getElementById("selIsbn").value;
      const selTitle = document.getElementById("selTitleItem");
      selTitle.innerHTML = `<option value="">-- Title --</option>`;
      document.getElementById("inpTotalUom").value = "";
      document.getElementById("inpDueDate").value = "";
      document.getElementById("btnStartTask").disabled = true;

      if (!isbn) return;
      const items = getInventory().filter(i => (i.project || "").trim() === proj.trim() && i.isbn === isbn && isTitleEligibleForWorkspace(i));

      const seenTitles = new Set();
      items.forEach(item => {
        const tKey = (item.title || "").trim().toLowerCase();
        if (seenTitles.has(tKey)) return;
        seenTitles.add(tKey);

        const opt = document.createElement("option");
        opt.value = item.id;
        opt.textContent = item.dueDate ? `${item.title} [Due: ${item.dueDate}]` : item.title;
        selTitle.appendChild(opt);
      });
    }

    function onTitleItemChange() {
      const invId = document.getElementById("selTitleItem").value;
      const btnStart = document.getElementById("btnStartTask");

      if (!invId) {
        document.getElementById("inpTotalUom").value = "";
        document.getElementById("inpDueDate").value = "";
        btnStart.disabled = true;
        return;
      }

      const item = getInventory().find(i => i.id === invId);
      if (!item) return;

      document.getElementById("selType").value = item.type || "Pages";
      document.getElementById("inpTotalUom").value = item.uom;
      document.getElementById("selStage").value = item.stage || "Alpha";

      const lockState = getTitleTaskLockState(item.project, item.isbn, item.title);
      const preferredTask = (!lockState.allTaskLocked && !lockState.takenTasks.has((item.task || "").trim().toLowerCase())) ? item.task : null;
      const hasAvailable = populateTaskDropdownForProject(item.project, "selTaskType", preferredTask, lockState);

      document.getElementById("inpDueDate").value = item.dueDate || "";
      document.getElementById("infoTargetInline").textContent = `${item.target} / shift`;

      const selStatus = document.getElementById("selStatus");
      const currentStatus = item.status || "YTS";
      if (![...selStatus.options].some(o => o.value === currentStatus)) {
        selStatus.innerHTML += `<option value="${currentStatus}">${currentStatus}</option>`;
      }
      selStatus.value = currentStatus;

      const activeTasks = getActiveTasks();
      const targetAssignee = document.getElementById("taskResourceSelect").value;
      btnStart.disabled = Boolean(activeTasks[targetAssignee]) || !hasAvailable;
    }

    function startTask() {
      const assignee = document.getElementById("taskResourceSelect").value;
      const invId = document.getElementById("selTitleItem").value;
      const chosenType = document.getElementById("selType").value;
      const chosenUom = parseFloat(document.getElementById("inpTotalUom").value) || 1;
      const chosenStage = document.getElementById("selStage").value;
      const chosenTask = document.getElementById("selTaskType").value;
      const chosenDue = document.getElementById("inpDueDate").value;

      if (!assignee || !invId || !chosenTask) return;

      const activeTasks = getActiveTasks();
      if (activeTasks[assignee]) {
        alert("This Assignee already has an active running task. Complete it first.");
        return;
      }

      const inv = getInventory();
      const baseItem = inv.find(i => i.id === invId);
      if (!baseItem) return;

      const lockState = getTitleTaskLockState(baseItem.project, baseItem.isbn, baseItem.title);
      if (lockState.allTaskLocked) {
        alert(`"All Task" is already selected or completed for this title. No further tasks can be started.`);
        window.refreshAllViews();
        return;
      }
      if (isAllTaskName(chosenTask) && lockState.takenTasks.size > 0) {
        alert(`Individual tasks are already in progress/completed on this title, so "All Task" cannot be selected.`);
        onTitleItemChange();
        return;
      }
      if (lockState.takenTasks.has(chosenTask.trim().toLowerCase())) {
        alert(`Task "${chosenTask}" is already in progress or completed for this title.`);
        onTitleItemChange();
        return;
      }

      const nowIso = new Date().toISOString();
      let targetRowId = baseItem.id;

      const isBaseFree = isYtsStatus(baseItem.status) &&
                         !Object.values(activeTasks).some(t => t.invId === baseItem.id);

      if (isBaseFree) {
        const idx = inv.findIndex(i => i.id === baseItem.id);
        inv[idx].status = "R1 WIP";
        inv[idx].assignee = assignee;
        inv[idx].type = chosenType;
        inv[idx].uom = chosenUom;
        inv[idx].stage = chosenStage;
        inv[idx].task = chosenTask;
        inv[idx].dueDate = chosenDue;
        inv[idx].startTime = nowIso;
      } else {
        targetRowId = "INV-TASK-" + Date.now();
        inv.push({
          id: targetRowId,
          project: baseItem.project,
          isbn: baseItem.isbn,
          title: baseItem.title,
          type: chosenType,
          uom: chosenUom,
          stage: chosenStage,
          task: chosenTask,
          dueDate: chosenDue,
          assignee: assignee,
          startTime: nowIso,
          endTime: "",
          target: baseItem.target,
          status: "R1 WIP"
        });
      }
      saveInventory(inv);

      activeTasks[assignee] = {
        invId: targetRowId,
        project: baseItem.project,
        isbn: baseItem.isbn,
        title: baseItem.title,
        type: chosenType,
        uom: chosenUom,
        stage: chosenStage,
        task: chosenTask,
        dueDate: chosenDue,
        target: baseItem.target,
        startTime: nowIso
      };
      saveActiveTasks(activeTasks);

      window.refreshAllViews();
    }

    function checkRunningTaskUI() {
      const assignee = document.getElementById("taskResourceSelect").value;
      const activeTasks = getActiveTasks();
      const task = activeTasks[assignee];

      const btnStart = document.getElementById("btnStartTask");
      const btnComp = document.getElementById("btnCompleteTask");
      const strip = document.getElementById("runningTaskStrip");
      const cellStart = document.getElementById("cellStartTime");
      const selStatus = document.getElementById("selStatus");

      const rowInputs = ["selProject", "selIsbn", "selTitleItem", "selType", "selStage", "selTaskType", "inpDueDate"];

      if (task) {
        const selProj = document.getElementById("selProject");
        if (![...selProj.options].some(o => o.value === task.project)) {
          selProj.innerHTML += `<option value="${task.project}">${task.project}</option>`;
        }
        selProj.value = task.project;

        const selIsbn = document.getElementById("selIsbn");
        selIsbn.innerHTML = `<option value="${task.isbn}">${task.isbn}</option>`;
        selIsbn.value = task.isbn;

        const selTitle = document.getElementById("selTitleItem");
        selTitle.innerHTML = `<option value="${task.invId}">${task.title}</option>`;
        selTitle.value = task.invId;

        document.getElementById("selType").value = task.type;
        document.getElementById("inpTotalUom").value = task.uom;
        document.getElementById("selStage").value = task.stage;
        populateTaskDropdownForProject(task.project, "selTaskType", task.task, null);
        document.getElementById("inpDueDate").value = task.dueDate || "";
        document.getElementById("infoTargetInline").textContent = `${task.target} / shift`;

        rowInputs.forEach(id => document.getElementById(id).disabled = true);
        selStatus.disabled = false;
        if (isYtsStatus(selStatus.value)) selStatus.value = "RFD";

        const st = new Date(task.startTime);
        cellStart.textContent = st.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });

        btnStart.classList.add("hidden");
        btnComp.classList.remove("hidden");
        strip.classList.remove("hidden");
        document.getElementById("runSummaryText").textContent = `${assignee} is working on ${task.isbn} (${task.title}) — Task: ${task.task} — Select final Status and click Save & End.`;
        updateLiveTimerDisplay();
      } else {
        rowInputs.forEach(id => document.getElementById(id).disabled = false);
        selStatus.disabled = false;
        cellStart.textContent = "--:--:--";
        btnStart.classList.remove("hidden");
        btnComp.classList.add("hidden");
        strip.classList.add("hidden");
        btnStart.disabled = !document.getElementById("selTitleItem").value;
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

      const completedUom = parseFloat(document.getElementById("inpTotalUom").value) || task.uom;
      const finalStatus = document.getElementById("selStatus").value || "RFD";
      const remarks = document.getElementById("completedRemarksInput").value.trim() || finalStatus;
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
        status: finalStatus,
        durationHours: durationHours,
        shiftTarget: task.target,
        efficiency: efficiency,
        remarks: remarks
      });
      saveLogs(logs);

      const inv = getInventory();
      const idx = inv.findIndex(i => i.id === task.invId);
      if (idx !== -1) {
        inv[idx].status = finalStatus;
        inv[idx].uom = completedUom;
        inv[idx].endTime = endIso;
        saveInventory(inv);
      }

      delete activeTasks[assignee];
      saveActiveTasks(activeTasks);

      document.getElementById("completedRemarksInput").value = "";
      document.getElementById("inpTotalUom").value = "";
      document.getElementById("inpDueDate").value = "";
      window.refreshAllViews();
    }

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
        tr.innerHTML = `
          <td class="excel-td font-bold text-slate-900">${name}</td>
          <td class="excel-td text-center text-slate-500">${roleTxt}</td>
          <td class="excel-td text-center">
            <span class="px-2 py-0.5 rounded-full text-[10px] font-semibold ${isOccupied ? "badge-occupied" : "badge-idle"}">
              ${isOccupied ? "Occupied" : "Idle"}
            </span>
          </td>
          <td class="excel-td text-slate-700">${isOccupied ? task.project : "-"}</td>
          <td class="excel-td font-mono text-slate-600 text-center">${isOccupied ? task.isbn : "-"}</td>
          <td class="excel-td font-medium text-slate-800">${isOccupied ? task.title : "-"}</td>
          <td class="excel-td text-center text-slate-600">${isOccupied ? task.type : "-"}</td>
          <td class="excel-td text-right font-bold text-slate-800">${isOccupied ? task.uom : "-"}</td>
          <td class="excel-td text-center text-slate-600">${isOccupied ? task.stage : "-"}</td>
          <td class="excel-td text-center text-slate-600">${isOccupied ? task.task : "-"}</td>
          <td class="excel-td text-center text-slate-600">${isOccupied ? (task.dueDate || "-") : "-"}</td>
          <td class="excel-td text-center text-slate-600">${stFmt}</td>
          <td class="excel-td text-center">
            ${isOccupied ? '<span class="px-1.5 py-0.5 rounded-full text-[10px] font-semibold badge-inprogress">R1 WIP</span>' : "-"}
          </td>
          <td class="excel-td text-right font-mono font-bold ${isOccupied ? "text-blue-700" : "text-slate-400"}">${timerTxt}</td>
        `;
        tbody.appendChild(tr);
      });

      const idleCount = Math.max(0, 7 - occupiedCount);
      const pct = Math.round((occupiedCount / 7) * 100);
      document.getElementById("kpiOccupied").textContent = occupiedCount;
      document.getElementById("kpiOccupiedPct").textContent = `${pct}% Active`;
      document.getElementById("kpiIdle").textContent = idleCount;
    }

    function normalizeDateString(rawDate) {
      if (rawDate === null || rawDate === undefined || rawDate === "") return "";
      if (typeof rawDate === "number" && rawDate > 20000) {
        const utcDays = Math.floor(rawDate - 25569);
        const dateObj = new Date(utcDays * 86400 * 1000);
        if (!isNaN(dateObj.getTime())) {
          return dateObj.toISOString().split("T")[0];
        }
      }
      const s = String(rawDate).trim();
      if (/^\d{4}-\d{2}-\d{2}$/.test(s)) return s;
      const dmy = s.match(/^(\d{1,2})[\/\-](\d{1,2})[\/\-](\d{4})$/);
      if (dmy) {
        const day = dmy[1].padStart(2, "0");
        const mon = dmy[2].padStart(2, "0");
        return `${dmy[3]}-${mon}-${day}`;
      }
      const d = new Date(s);
      if (!isNaN(d.getTime())) {
        return d.toISOString().split("T")[0];
      }
      return s;
    }

    function preserveExactQcStatus(rawSt) {
      if (rawSt === null || rawSt === undefined) return "YTS";
      const s = String(rawSt).trim();
      return s || "YTS";
    }

    function mapRowsToInventory(rows2D, sourcePrefix) {
      if (!rows2D || rows2D.length < 2) return [];
      const headers = rows2D[0].map(h => String(h || "").toLowerCase().trim());
      const findCol = (keywords) => headers.findIndex(h => keywords.some(k => h.includes(k)));

      const idxProj = findCol(["project"]);
      const idxIsbn = findCol(["isbn"]);
      const idxTitle = findCol(["title"]);
      const idxType = findCol(["type"]);
      const idxUom = findCol(["uom", "pages", "count"]);
      const idxStage = findCol(["stage"]);
      const idxTask = findCol(["task"]);
      const idxDue = findCol(["client due", "due date", "due"]);
      const idxAssignee = findCol(["assignee"]);
      let idxStatus = findCol(["qc current status", "qc status", "current status"]);
      if (idxStatus === -1) idxStatus = findCol(["status"]);

      const pm = getProjectMaster();
      const defaultProj = Object.keys(pm)[0] || "P16335375_Haremi Ltd : Haremi_FL_ePub_Remediation";
      const seenSheetKeys = new Set();
      const mapped = [];

      for (let i = 1; i < rows2D.length; i++) {
        const cols = rows2D[i];
        if (!cols || cols.length === 0) continue;

        const proj = (idxProj !== -1 && cols[idxProj]) ? String(cols[idxProj]).trim() : (cols[0] ? String(cols[0]).trim() : defaultProj);
        const isbn = (idxIsbn !== -1 && cols[idxIsbn]) ? String(cols[idxIsbn]).trim() : (cols[1] ? String(cols[1]).trim() : "");
        const title = (idxTitle !== -1 && cols[idxTitle]) ? String(cols[idxTitle]).trim() : (cols[2] ? String(cols[2]).trim() : "");
        if (!isbn && !title) continue;

        const matchedKey = Object.keys(pm).find(k => k.trim().toLowerCase() === proj.toLowerCase());
        const targetVal = (matchedKey && pm[matchedKey].target) ? pm[matchedKey].target : 100;
        const defTask = (matchedKey && pm[matchedKey].tasks && pm[matchedKey].tasks.length) ? pm[matchedKey].tasks[0] : "All Task";
        const rawDue = (idxDue !== -1) ? cols[idxDue] : (cols[7] || "");
        const rawStatus = (idxStatus !== -1) ? cols[idxStatus] : (cols[11] || "");
        const rawUom = (idxUom !== -1) ? cols[idxUom] : (cols[4] || 50);

        const rowObj = {
          id: `${sourcePrefix}-${Date.now()}-${i}`,
          project: matchedKey || proj || defaultProj,
          isbn: isbn || "ISBN-NA",
          title: title || "Untitled",
          type: (idxType !== -1 && cols[idxType]) ? String(cols[idxType]).trim() : (cols[3] ? String(cols[3]).trim() : "Pages"),
          uom: parseInt(rawUom, 10) || 50,
          stage: (idxStage !== -1 && cols[idxStage]) ? String(cols[idxStage]).trim() : (cols[5] ? String(cols[5]).trim() : "Alpha"),
          task: (idxTask !== -1 && cols[idxTask]) ? String(cols[idxTask]).trim() : (cols[6] ? String(cols[6]).trim() : defTask),
          dueDate: normalizeDateString(rawDue),
          assignee: (idxAssignee !== -1 && cols[idxAssignee]) ? String(cols[idxAssignee]).trim() : "",
          startTime: "",
          endTime: "",
          target: targetVal,
          status: preserveExactQcStatus(rawStatus)
        };

        const key = makeRowKey(rowObj);
        if (!seenSheetKeys.has(key)) {
          seenSheetKeys.add(key);
          mapped.push(rowObj);
        }
      }
      return mapped;
    }

    function toggleGoogleSheetModal(show) {
      if (!isAdmin()) return;
      document.getElementById("googleSheetModal").classList.toggle("hidden", !show);
      document.getElementById("gsheetStatusMsg").classList.add("hidden");
    }

    function extractGoogleSheetCsvUrl(rawUrl) {
      const match = rawUrl.match(/\/spreadsheets\/d\/([a-zA-Z0-9-_]+)/);
      if (!match) return null;
      const sheetId = match[1];
      const gidMatch = rawUrl.match(/gid=([0-9]+)/);
      const gidParam = gidMatch ? `&gid=${gidMatch[1]}` : "";
      return `https://docs.google.com/spreadsheets/d/${sheetId}/export?format=csv${gidParam}`;
    }

    // ==================== DUPLICATE-FREE UPSERT SYNC ====================
    async function fetchAndProcessGoogleSheet(url, replaceExisting) {
      const csvUrl = extractGoogleSheetCsvUrl(url);
      if (!csvUrl) {
        throw new Error("Invalid Google Sheet URL. Make sure it contains /spreadsheets/d/...");
      }

      const resp = await fetch(`${csvUrl}&_t=${Date.now()}`);
      if (!resp.ok) {
        throw new Error("Unable to fetch Google Sheet. Ensure Share access is set to 'Anyone with the link (Viewer)'.");
      }

      const csvText = await resp.text();
      if (csvText.trim().startsWith("<!DOCTYPE html>")) {
        throw new Error("Google Sheet is restricted. Change Share permission to 'Anyone with the link' and try again.");
      }

      const workbook = XLSX.read(csvText, { type: "string" });
      const worksheet = workbook.Sheets[workbook.SheetNames[0]];
      const rows2D = XLSX.utils.sheet_to_json(worksheet, { header: 1, defval: "" });
      const importedRows = mapRowsToInventory(rows2D, "INV-GS");

      const currentInv = deduplicateInventoryList(getInventory());
      const existingMap = new Map();
      currentInv.forEach(item => existingMap.set(makeRowKey(item), item));

      let addedCount = 0;
      let updatedCount = 0;
      const mergedMap = new Map();

      if (!replaceExisting) {
        currentInv.forEach(item => mergedMap.set(makeRowKey(item), item));
      } else {
        currentInv.forEach(item => {
          const st = (item.status || "").trim().toLowerCase();
          if (st === "r1 wip" || st === "in progress" || item.startTime) {
            mergedMap.set(makeRowKey(item), item);
          }
        });
      }

      importedRows.forEach(sheetRow => {
        const key = makeRowKey(sheetRow);
        if (existingMap.has(key)) {
          const prev = existingMap.get(key);
          const prevStatusLower = (prev.status || "").trim().toLowerCase();
          const isLocallyTracked = prevStatusLower === "r1 wip" || prevStatusLower === "in progress" || Boolean(prev.startTime);

          mergedMap.set(key, {
            ...prev,
            type: sheetRow.type || prev.type,
            uom: sheetRow.uom || prev.uom,
            dueDate: sheetRow.dueDate || prev.dueDate,
            target: sheetRow.target || prev.target,
            assignee: prev.assignee || sheetRow.assignee,
            status: isLocallyTracked ? prev.status : sheetRow.status
          });
          updatedCount++;
        } else {
          mergedMap.set(key, sheetRow);
          addedCount++;
        }
      });

      const finalInventory = Array.from(mergedMap.values());
      await saveInventory(finalInventory);
      localStorage.setItem("dt_ebook_gsheet_url", url);
      return { totalSheetRows: importedRows.length, addedCount, updatedCount, finalCount: finalInventory.length };
    }

    async function removeExistingDuplicatesNow() {
      if (!isAdmin()) return;
      const current = getInventory();
      const cleaned = deduplicateInventoryList(current);
      const removed = current.length - cleaned.length;
      if (removed === 0) {
        alert("No duplicate rows found! Inventory is already clean.");
        return;
      }
      await saveInventory(cleaned);
      window.refreshAllViews();
      alert(`Cleaned ${removed} duplicate rows! Remaining unique rows: ${cleaned.length}`);
    }

    async function handleGoogleSheetImport(e) {
      e.preventDefault();
      if (!isAdmin()) return;
      const url = document.getElementById("gsheetUrlInput").value.trim();
      const replaceExisting = document.getElementById("gsheetReplaceExisting").checked;
      const statusEl = document.getElementById("gsheetStatusMsg");
      const btn = document.getElementById("btnFetchGsheet");

      btn.disabled = true;
      btn.textContent = "Fetching...";
      statusEl.classList.add("hidden");

      try {
        const res = await fetchAndProcessGoogleSheet(url, replaceExisting);
        document.getElementById("gsheetLinkedBanner").classList.remove("hidden");
        document.getElementById("gsheetUrlDisplay").textContent = url;
        toggleGoogleSheetModal(false);
        window.refreshAllViews();
        alert(`Google Sheet Synced (No Duplicates)!\n• New Rows Added: ${res.addedCount}\n• Existing Rows Updated: ${res.updatedCount}\n• Total Unique Rows: ${res.finalCount}`);
      } catch (err) {
        statusEl.textContent = err.message;
        statusEl.className = "text-xs p-2.5 rounded-lg bg-red-50 text-red-700 border border-red-200";
        statusEl.classList.remove("hidden");
      } finally {
        btn.disabled = false;
        btn.textContent = "Fetch & Sync Inventory";
      }
    }

    async function syncSavedGoogleSheet() {
      if (!isAdmin()) return;
      const savedUrl = localStorage.getItem("dt_ebook_gsheet_url");
      if (!savedUrl) {
        toggleGoogleSheetModal(true);
        return;
      }
      try {
        const res = await fetchAndProcessGoogleSheet(savedUrl, true);
        window.refreshAllViews();
        alert(`Google Sheet Synced (No Duplicates)!\n• New Rows Added: ${res.addedCount}\n• Existing Rows Updated: ${res.updatedCount}\n• Total Unique Rows: ${res.finalCount}`);
      } catch (err) {
        alert(err.message);
      }
    }

    function updateInventoryRowStatus(invId, newStatus) {
      if (!isAdmin()) return;
      const inv = getInventory();
      const idx = inv.findIndex(i => i.id === invId);
      if (idx !== -1) {
        inv[idx].status = newStatus;
        saveInventory(inv);
        window.refreshAllViews();
      }
    }

    function renderInventoryTable() {
      const inv = getInventory();
      const search = document.getElementById("invSearch").value.toLowerCase();
      const projFilter = document.getElementById("invProjectFilter").value;
      const stageFilter = document.getElementById("invStageFilter").value;
      const statusFilter = document.getElementById("invStatusFilter").value;

      const filtered = inv.filter(item => {
        const matchText = `${item.project} ${item.isbn} ${item.title} ${item.assignee} ${item.dueDate} ${item.status}`.toLowerCase().includes(search);
        const matchProj = projFilter === "ALL" || item.project === projFilter;
        const matchStage = stageFilter === "ALL" || item.stage === stageFilter;
        const matchStat = statusFilter === "ALL" || (item.status || "").trim() === statusFilter;
        return matchText && matchProj && matchStage && matchStat;
      });

      const tbody = document.getElementById("inventoryTableBody");
      tbody.innerHTML = "";
      filtered.forEach(item => {
        const stFmt = item.startTime ? new Date(item.startTime).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "-";
        const etFmt = item.endTime ? new Date(item.endTime).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" }) : "-";
        const statusOptions = [...QC_STATUS_ORDER];
        if (item.status && !statusOptions.includes(item.status)) {
          statusOptions.unshift(item.status);
        }
        const optionsHtml = statusOptions.map(s => `<option value="${s}" ${item.status === s ? "selected" : ""}>${s}</option>`).join("");

        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td class="excel-td text-center font-semibold text-blue-800">${item.dueDate || "-"}</td>
          <td class="excel-td font-medium text-slate-900">${item.project}</td>
          <td class="excel-td font-mono text-slate-700 text-center">${item.isbn}</td>
          <td class="excel-td font-semibold text-slate-800">${item.title}</td>
          <td class="excel-td text-center text-slate-600">${item.type}</td>
          <td class="excel-td text-right font-bold text-slate-900">${item.uom}</td>
          <td class="excel-td text-center">${item.stage}</td>
          <td class="excel-td text-center text-slate-700">${item.task}</td>
          <td class="excel-td text-center font-medium text-slate-800">${item.assignee || "-"}</td>
          <td class="excel-td text-center text-slate-600">${stFmt}</td>
          <td class="excel-td text-center text-slate-600">${etFmt}</td>
          <td class="excel-td text-center">
            <select onchange="updateInventoryRowStatus('${item.id}', this.value)" class="px-1.5 py-1 rounded text-[10px] font-semibold border border-slate-300 ${getStatusBadgeClass(item.status)}">
              ${optionsHtml}
            </select>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function renderProjectMasterTable() {
      if (!isAdmin()) return;
      const pm = getProjectMaster();
      const tbody = document.getElementById("projectMasterTableBody");
      tbody.innerHTML = "";

      Object.entries(pm).forEach(([projName, config]) => {
        const badges = config.tasks.map(t => `<span class="inline-block px-2 py-0.5 mr-1 mb-1 rounded bg-blue-50 text-blue-700 border border-blue-200 font-medium">${t}</span>`).join("");
        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td class="excel-td font-bold text-slate-900">${projName}</td>
          <td class="excel-td text-center font-semibold">${config.target} / shift</td>
          <td class="excel-td">${badges}</td>
          <td class="excel-td text-center whitespace-nowrap">
            <button type="button" onclick="editProjectMaster('${projName.replace(/'/g, "\\'")}')" class="text-blue-600 hover:underline font-semibold">Edit Tasks</button>
          </td>
        `;
        tbody.appendChild(tr);
      });
    }

    function toggleProjectModal(show) {
      if (!isAdmin()) return;
      document.getElementById("projectMasterModal").classList.toggle("hidden", !show);
      if (show) {
        document.getElementById("pmName").value = "";
        document.getElementById("pmName").readOnly = false;
        document.getElementById("pmTarget").value = 100;
        document.getElementById("pmTasks").value = "All Task\n";
      }
    }

    function editProjectMaster(projName) {
      if (!isAdmin()) return;
      const pm = getProjectMaster();
      const cfg = pm[projName];
      if (!cfg) return;
      toggleProjectModal(true);
      document.getElementById("pmName").value = projName;
      document.getElementById("pmTarget").value = cfg.target;
      document.getElementById("pmTasks").value = cfg.tasks.join("\n");
    }

    async function handleSaveProjectMaster(e) {
      e.preventDefault();
      if (!isAdmin()) return;
      const name = document.getElementById("pmName").value.trim();
      const target = parseInt(document.getElementById("pmTarget").value, 10) || 100;
      const tasks = document.getElementById("pmTasks").value.split(/\r?\n/).map(t => t.trim()).filter(Boolean);

      if (!name || tasks.length === 0) return;
      if (!tasks.includes("All Task")) tasks.unshift("All Task");

      const btn = document.getElementById("btnSaveProjectMaster");
      btn.disabled = true;
      btn.textContent = "Saving...";

      try {
        const pm = getProjectMaster();
        pm[name] = { target, tasks };
        const synced = await saveProjectMaster(pm);
        toggleProjectModal(false);
        window.refreshAllViews();
        if (synced) {
          alert(`Saved "${name}" & synced to Cloud for all team members!`);
        } else {
          alert(`Saved "${name}" locally. Connect Team Sync URL to sync with other logins.`);
        }
      } finally {
        btn.disabled = false;
        btn.textContent = "Save Project Configuration";
      }
    }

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
          <td class="excel-td text-slate-700">${l.project}</td>
          <td class="excel-td font-mono text-slate-600 text-center">${l.isbn}</td>
          <td class="excel-td font-semibold text-slate-800">${l.title}</td>
          <td class="excel-td text-center text-slate-600">${l.type}</td>
          <td class="excel-td text-right font-bold">${l.uom}</td>
          <td class="excel-td text-center text-slate-700">${l.stage}</td>
          <td class="excel-td text-center text-slate-700">${l.task}</td>
          <td class="excel-td text-center text-slate-600">${l.dueDate || "-"}</td>
          <td class="excel-td text-center font-semibold text-slate-900">${l.assignee}</td>
          <td class="excel-td text-center text-slate-600">${st}</td>
          <td class="excel-td text-center text-slate-600">${et}</td>
          <td class="excel-td text-center">
            <span class="px-1.5 py-0.5 rounded-full text-[10px] font-semibold ${getStatusBadgeClass(l.status)}">${l.status || "RFD"}</span>
          </td>
          <td class="excel-td text-right font-bold ${l.efficiency >= 100 ? "text-emerald-600" : "text-amber-600"}">${l.efficiency}%</td>
        `;
        logBody.appendChild(tr);
      });
    }

    function exportReportExcel() {
      const logs = getFilteredLogsForReport();
      const rows = [
        ["Project Name", "Ebook_ISBN", "Title Name", "Type", "Total UOM", "Stage", "Task", "Client Due Date", "Assignee", "Start Time", "End Time", "Status", "Duration (Hrs)", "Efficiency %", "Remarks"]
      ];
      logs.forEach(l => {
        rows.push([
          l.project,
          l.isbn,
          l.title,
          l.type,
          l.uom,
          l.stage,
          l.task,
          l.dueDate || "",
          l.assignee,
          new Date(l.startTime).toLocaleTimeString(),
          new Date(l.endTime).toLocaleTimeString(),
          l.status || "RFD",
          l.durationHours,
          `${l.efficiency}%`,
          l.remarks
        ]);
      });
      const ws = XLSX.utils.aoa_to_sheet(rows);
      const wb = XLSX.utils.book_new();
      XLSX.utils.book_append_sheet(wb, ws, "Productivity_Report");
      XLSX.writeFile(wb, `DT_eBook_Report_${currentReportPeriod.toUpperCase()}_${new Date().toISOString().split("T")[0]}.xlsx`);
    }

    function exportReportCsv() {
      const logs = getFilteredLogsForReport();
      const headers = [
        "Project Name",
        "Ebook_ISBN",
        "Title Name",
        "Type",
        "Total UOM",
        "Stage",
        "Task",
        "Client Due Date",
        "Assignee",
        "Start Time",
        "End Time",
        "Status",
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
        l.status || "RFD",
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

    window.addEventListener("DOMContentLoaded", async () => {
      await pullStateFromCloud(false);
      const savedUser = localStorage.getItem("dt_ebook_persisted_user");
      if (savedUser) {
        window.currentUser = JSON.parse(savedUser);
        initAppShell();
      }
    });
  </script>
</body>
</html>
