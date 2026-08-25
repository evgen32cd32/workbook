using System.Diagnostics;
using System.Reflection;
using System.Reflection.Metadata;

class AoC10
{
    public static void Main(string[] args)
    {
        string declaringTypeName = MethodBase.GetCurrentMethod()?.DeclaringType?.Name ?? "";
        string shortSuffix = declaringTypeName.Length >= 2 ? declaringTypeName[^2..] : declaringTypeName;
        string path = $"../../../../../data/advent2025/advent_{shortSuffix}.txt";

        long firstAnswer = 0;
        long secondAnswer = 0;

        int rowint = 0;
        foreach (string row in File.ReadAllLines(path))
        {
            rowint++;
            string[] data = row.Split();
            int state = data[0][1..^1].Index().Select(v => (v.Item == '#' ? 1 : 0) * (1 << v.Index)).Sum();

            List<int> buttons = [.. data[1..^1].Select(b => b[1..^1].Split(',').Select(a => 1 << int.Parse(a)).Sum())];
            
            int k = 0;
            HashSet<int> toCheck = [state];
            HashSet<int> visited = [state];
            while (true)
            {
                k += 1;
                int c = 0;
                HashSet<int> newToCheck = [];
                foreach (int a in toCheck)
                {
                    foreach (int b in buttons)
                    {
                        c = a ^ b;
                        if (c == 0)
                        {
                            firstAnswer += k;
                            break;
                        }
                        if (!visited.Contains(c))
                        {
                            newToCheck.Add(c);
                        }
                    }
                    if (c == 0)
                    {
                        break;
                    }
                }
                if (c == 0)
                {
                    break;
                }
                toCheck = newToCheck;
                visited.UnionWith(newToCheck);
            }

            
            // integer linear programming - wrong answer in Gomory algorithm
            List<int> joltage = [.. data[^1][1..^1].Split(',').Select(int.Parse)];
            List<List<int>> buttonLists = [.. data[1..^1].Select(b => b[1..^1].Split(',').Select(int.Parse).ToList())];

            List<List<double>> A = [];

            List<string> rows = [];
            List<string> columns = [];

            double accuracy = 0.000000001d;

            for (int i = 0; i < joltage.Count; i++)
            {
                A.Add([]);
                rows.Add($"z_{i}");
                for (int j = 0; j < buttonLists.Count; j++)
                {
                    if (i == 0)
                    {
                        columns.Add($"x_{j}");
                    }
                    A[i].Add(0.0d);
                    foreach (int bi in buttonLists[j])
                    {
                        if (bi == i)
                        {
                            A[i][^1] += 1;
                            break;
                        }
                    }
                }
                A[i].Add(joltage[i]);
            }
            A.Add([]);
            for (int j = 0; j < A[0].Count; j++)
            {
                A[^1].Add(0.0d);
                for (int i = 0; i < joltage.Count; i++)
                {
                    A[^1][j] -= A[i][j];
                }
            }
            List<List<double>> newA = [.. A.Select(x => x.Select(v => 0.0d).ToList())];

            int simplex = 0;
            bool solutionFound = false;
            while (!solutionFound)
            {
                //Console.WriteLine($"Optimal: {!A[^1][0..^1].Any(x => x < -accuracy)}");
                //Console.WriteLine($"B = ({string.Join(", ", A.Select(x => x[^1]))})");
                while (A[^1][0..^1].Any(x => x < -accuracy))
                {
                    int r = -1, s = -1;
                    double minD = double.MaxValue;
                    for (int j = 0; j < A[^1].Count - 1; j++)
                    {
                        if (A[^1][j] < minD)
                        {
                            minD = A[^1][j];
                            s = j;
                        }
                    }
                    minD = double.MaxValue;
                    for (int i = 0; i < A.Count - 1; i++)
                    {

                        if (A[i][s] > 0)
                        {
                            double diff =  A[i][^1] / A[i][s];
                            if (diff < minD)
                            {
                                minD = diff;
                                r = i;
                            }
                        }
                    }
                    (columns[s], rows[r]) = (rows[r], columns[s]);
                    newA[r][s] = 1 / A[r][s];
                    for (int i = 0; i < A.Count; i++)
                    {
                        for (int j = 0; j < A[r].Count; j++)
                        {
                            if (i == r && j == s)
                            {
                                continue;
                            }
                            if (i == r)
                            {
                                newA[r][j] = A[r][j] / A[r][s];
                            }
                            else if (j == s)
                            {
                                newA[i][s] = - A[i][s] / A[r][s];
                            }
                            else
                            {
                                newA[i][j] = A[i][j] - A[r][j] * A[i][s] / A[r][s];
                            }
                        }
                    }
                    (A, newA) = (newA, A);
                }
                if (simplex == 0)
                {
                    Debug.Assert(Math.Abs(A[^1][^1]) < accuracy);
                    HashSet<int> colsToDel = [.. columns.Index().Where(x => x.Item[0] == 'z').Select(x => x.Index)];
                    columns = [.. columns.Where(x => x[0] != 'z')];
                    newA = [];
                    for (int i = 0; i < A.Count - 1; i++)
                    {
                        newA.Add([]);
                        for (int j = 0; j < A[0].Count; j++)
                        {
                            if (colsToDel.Contains(j))
                            {
                                continue;
                            }
                            newA[i].Add(A[i][j]);
                        }
                    }
                    newA.Add([]);
                    for (int j = 0; j < newA[0].Count; j++)
                    {
                        newA[^1].Add(1.0d);
                        for (int i = 0; i < joltage.Count; i++)
                        {
                            newA[^1][j] -= newA[i][j];
                        }
                    }
                    newA[^1][^1] -= 1.0d;
                    A = [];
                    for (int i = 0; i < newA.Count; i++)
                    {
                        A.Add([]);
                        for (int j = 0; j < newA[0].Count; j++)
                        {
                            A[i].Add(newA[i][j]);
                        }
                    }
                }
                else
                {
                    double minD = 0.0d;
                    int f = -1;
                    for (int i = 0; i < A.Count - 1; i++)
                    {
                        double residual = A[i][^1] - Math.Floor(A[i][^1]);
                        if (residual > accuracy && (1 - residual) > accuracy && minD < residual)
                        {
                            minD = residual;
                            f = i;
                        }
                    }
                    if (minD < accuracy)
                    {
                        solutionFound = true;
                        break;
                    }
                    List<double> addRow = [];
                    for (int j = 0; j < A[0].Count; j++)
                    {
                        addRow.Add(A[f][j] - Math.Floor(A[f][j]));
                    }
                    minD = double.MaxValue;
                    f = -1;
                    for (int j = 0; j < A[0].Count - 1; j++)
                    {
                        if (addRow[j] > accuracy && addRow[j] < minD)
                        {
                            minD = addRow[j];
                            f = j;
                        }
                    }
                    for (int j = 0; j < addRow.Count; j++)
                    {
                        addRow[j] /= minD;
                    }
                    List<double> addColumn = [.. A.Select(x => 0)];
                    addColumn[^1] = -1 / minD;
                    for (int i = 0; i < A.Count - 1; i++)
                    {
                        for (int j = 0; j < A[0].Count; j++)
                        {
                            if (j == f)
                            {
                                continue;
                            }
                            A[i][j] -= A[i][f] * addRow[j];
                        }
                        addColumn[i] -= A[i][f] * addColumn[^1];
                    }
                    rows.Add(columns[f]);
                    //Console.WriteLine("d is used");
                    columns[f] = "d";
                    for (int i = 0; i < A.Count; i++)
                    {
                        A[i][f] = addColumn[i];
                    }
                    for (int j = 0; j < A[^1].Count; j++)
                    {
                        if (j == f)
                        {
                            A[^1][j] = addColumn[^1];
                        }
                        else
                        {
                            A[^1][j] = addRow[j];
                        }
                    }
                    A.Add([]);
                    for (int j = 0; j < A[0].Count; j++)
                    {
                        A[^1].Add(j < columns.Count && columns[j][0] == 'x' ? 1.0d : 0.0d);
                        for (int i = 0; i < A.Count - 1; i++)
                        {
                            //Console.WriteLine($"{i} {j} {rows[i][0]} {rows[i][0] == 'x'} {A[i][j]}");
                            A[^1][j] -= A[i][j] * (rows[i][0] == 'x' ? 1.0d : 0.0d);
                            //Console.WriteLine($"{A[i][j] * (rows[i][0] == 'x' ? 1.0d : 0.0d)} {A[^1][j]}");
                        }
                    }
                    newA = [.. A.Select(x => x.Select(v => 0.0d).ToList())];
                }
                simplex++;
            }

            for (int i = 0; i < A.Count - 1; i++)
            {
                if (rows[i][0] == 'x')
                {
                    int value = Convert.ToInt32(A[i][^1]);
                    secondAnswer += value;

                    foreach (int bi in buttonLists[int.Parse(rows[i][2..])])
                    {
                        joltage[bi] -= value;
                    }
                    //Console.WriteLine($"{rows[i]} {A[i][^1]}");
                }
                else if (Math.Abs(A[i][^1]) >= accuracy)
                {
                    Console.WriteLine($"XPEHb: {rows[i]} {A[i][^1]}");
                }
            }
            Console.WriteLine($"{rowint} {secondAnswer} {joltage.Sum()}");


            // Smart Iteration variant - too long
            /*List<int> joltage = [.. data[^1][1..^1].Split(',').Select(int.Parse)];
            List<List<int>> buttonLists = [.. data[1..^1].Select(b => b[1..^1].Split(',').Select(int.Parse).ToList())];
            Dictionary<int,int> jCount = joltage.Index().Select(x => (Key: x.Index, Value: 0)).ToDictionary();
            foreach (List<int> bl in buttonLists)
            {
                foreach(int b in bl)
                {
                    jCount[b] += 1;
                }
            }
            int CompareLists(List<int> a, List<int> b)
            {
                int cmp1 = a.Select(x => jCount[x]).Min().CompareTo(b.Select(x => jCount[x]).Min());
                int cmp2 = b.Count.CompareTo(a.Count);
                if (cmp2 != 0)
                {
                    return cmp2;
                }
                return cmp1;
            }

            buttonLists.Sort(CompareLists);

            int curButton = 0;
            int joltageSum = joltage.Sum();
            Dictionary<int,int> pressed = [];
            List<HashSet<int>> buttonHash = [.. buttonLists.Select(x => x.ToHashSet())];
            for (int i = buttonHash.Count - 1; i > 0; i--)
            {
                buttonHash[i-1].UnionWith(buttonHash[i]);
            }
            HashSet<int> nonzeros = [.. joltage.Index().Where(x => x.Item > 0).Select(x => x.Index)];
            while (true)
            {
                //Console.WriteLine('('+string.Join(',',buttonLists[curButton])+')');
                //Console.WriteLine(string.Join(' ', pressed.Select(x => $"({x.Key}:{x.Value})")));
                if (curButton < buttonLists.Count)
                {
                    if (!pressed.ContainsKey(curButton))
                    {
                        pressed[curButton] = 0;
                    }
                    int times = int.MaxValue;
                    foreach (int b in buttonLists[curButton])
                    {
                        times = Math.Min(times, joltage[b]);
                    }
                    if (curButton == buttonLists.Count - 2)
                    {
                        while (times > 0 && (joltageSum - times * buttonLists[curButton].Count) % buttonLists[^1].Count > 0)
                        {
                            times--;
                        }
                    }
                    if (times > 0)
                    {
                        int joltageDiff = times * buttonLists[curButton].Count;
                        if (joltageSum == joltageDiff)
                        {
                            pressed[curButton] = times;
                            secondAnswer += pressed.Values.Sum();
                            //Console.WriteLine(string.Join(' ', pressed.Select(x => $"({x.Key}:{x.Value})")));
                            Console.WriteLine($"{rowint} {secondAnswer} {sw.ElapsedMilliseconds}");
                            break;
                        }
                        if (curButton < buttonLists.Count - 1)
                        {
                            pressed[curButton] = times;
                            foreach (int b in buttonLists[curButton])
                            {
                                joltage[b] -= times;
                                if (joltage[b] == 0)
                                {
                                    nonzeros.Remove(b);
                                }
                            }
                            joltageSum -= joltageDiff;
                        }
                    }
                }
                if (curButton >= buttonLists.Count - 1)
                {
                    for (int i = curButton - 1; i >= 0; i--)
                    {
                        if (!pressed.ContainsKey(i))
                        {
                            continue;
                        }
                        if (pressed[i] > 0)
                        {
                            pressed[i] -= 1;
                            foreach (int b in buttonLists[i])
                            {
                                if (joltage[b] == 0)
                                {
                                    nonzeros.Add(b);
                                }
                                joltage[b] += 1;
                            }
                            joltageSum += buttonLists[i].Count;
                            curButton = i + 1;
                            if (nonzeros.Except(buttonHash[curButton]).Any())
                            {
                                curButton = buttonLists.Count;
                            }
                            break;
                        }
                    }
                }
                else
                {
                    curButton++;
                    if (nonzeros.Except(buttonHash[curButton]).Any())
                    {
                        curButton = buttonLists.Count;
                    }
                }
            }*/
        }

        Console.WriteLine($"First answer: {firstAnswer}");
        Console.WriteLine($"Second answer: {secondAnswer}");
    }
}