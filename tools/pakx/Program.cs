using LSLib.LS;
using LSLib.LS.Enums;
var cmd = args[0];
var game = Game.DivinityOriginalSin2DE;
switch (cmd) {
  case "extract": {
    using var p = new PackageReader().Read(args[1]);
    foreach (var f in p.Files) {
      if (f.IsDeletion()) continue;
      var outp = Path.Combine(args[2], f.Name.Replace('\\', '/'));
      Directory.CreateDirectory(Path.GetDirectoryName(outp));
      using var s = f.CreateContentReader(); using var o = File.Create(outp); s.CopyTo(o);
    }
    break; }
  case "list": { using var p = new PackageReader().Read(args[1]); Console.WriteLine("version=" + p.Metadata.Version); foreach (var f in p.Files) Console.WriteLine(f.Name + "\t" + f.Size()); break; }
  case "create": {
    var b = new PackageBuildData { Version = game.PAKVersion(), Compression = CompressionMethod.LZ4, CompressionLevel = LSCompressionLevel.Default };
    var root = Path.GetFullPath(args[1]);
    foreach (var file in Directory.EnumerateFiles(root, "*", SearchOption.AllDirectories).OrderBy(x => x, StringComparer.Ordinal))
      b.Files.Add(PackageBuildInputFile.CreateFromFilesystem(file, Path.GetRelativePath(root, file).Replace('\\', '/')));
    Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(args[2])));
    using (var w = PackageWriterFactory.Create(b, args[2])) w.Write();
    break; }
  case "tolsx": {
    int n = 0, bad = 0;
    foreach (var f in Directory.EnumerateFiles(Path.GetFullPath(args[1]), "*", SearchOption.AllDirectories).ToList()) {
      var ext = Path.GetExtension(f).ToLowerInvariant();
      if (ext != ".lsf" && ext != ".lsb" && ext != ".lsbs" && ext != ".lsbc" && ext != ".lsfx") continue;
      try { var r = ResourceUtils.LoadResource(f, ResourceLoadParameters.FromGameVersion(game));
        ResourceUtils.SaveResource(r, f + ".lsx", ResourceConversionParameters.FromGameVersion(game)); File.Delete(f); n++; }
      catch (Exception e) { bad++; Console.WriteLine("BAD " + f + " " + e.Message); }
    }
    Console.WriteLine("converted " + n + " bad " + bad); break; }
  case "fromlsx": {
    int n = 0;
    foreach (var f in Directory.EnumerateFiles(Path.GetFullPath(args[1]), "*.lsx", SearchOption.AllDirectories).ToList()) {
      var inner = f.Substring(0, f.Length - 4); var ext = Path.GetExtension(inner).ToLowerInvariant();
      if (ext != ".lsf" && ext != ".lsb" && ext != ".lsbs" && ext != ".lsbc" && ext != ".lsfx") continue;
      var r = ResourceUtils.LoadResource(f, ResourceFormat.LSX, ResourceLoadParameters.FromGameVersion(game));
      var fmt = ext == ".lsb" || ext == ".lsbs" || ext == ".lsbc" ? ResourceFormat.LSB : ResourceFormat.LSF;
      ResourceUtils.SaveResource(r, inner, fmt, ResourceConversionParameters.FromGameVersion(game)); File.Delete(f); n++;
    }
    Console.WriteLine("restored " + n); break; }
  case "validate": {
    int n = 0;
    foreach (var f in Directory.EnumerateFiles(Path.GetFullPath(args[1]), "*", SearchOption.AllDirectories)) {
      var ext = Path.GetExtension(f).ToLowerInvariant();
      if (ext != ".lsf" && ext != ".lsb" && ext != ".lsx") continue;
      try { ResourceUtils.LoadResource(f, ResourceLoadParameters.FromGameVersion(game)); n++; } catch (Exception e) { Console.WriteLine("BAD " + f + " " + e.Message); }
    }
    Console.WriteLine("loaded ok " + n); break; }
  case "convert": {
    var r = ResourceUtils.LoadResource(args[1], ResourceLoadParameters.FromGameVersion(game));
    Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(args[2])));
    ResourceUtils.SaveResource(r, args[2], ResourceConversionParameters.FromGameVersion(game)); break; }
}
