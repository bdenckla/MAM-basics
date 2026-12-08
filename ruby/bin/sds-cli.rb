# SPDX-License-Identifier: GPL-3.0-only
require_relative '../lib/mam/sds'
if ARGV == ['--help']
  puts 'SDS NDJSON: {"verse":...,"sidecar":...}; --inventory prints closed tables'
elsif ARGV == ['--inventory']
  puts JSON.generate(MAM::SDS::TABLES.merge('characters' => (0..0xfb1e).filter_map { |c|
    flags = [MAM::SDS.letter(c), MAM::SDS.dependency(c), MAM::SDS.other(c), MAM::SDS.silluq_mark(c)]
    flags.any? ? [c, *flags, MAM::SDS.priority(c)] : nil
  }))
elsif ARGV.empty?
  STDIN.each_line do |line|
    request = JSON.parse(line)
    raise 'invalid transport envelope' unless request.is_a?(Hash) && request.keys.sort == %w[sidecar verse]
    before = Marshal.dump(request)
    begin
      result = MAM::SDS.apply_sds(request['verse'], request['sidecar'])
      # Mutate a separate copy through every container/string to check ownership.
      detached = MAM::SDS.fresh(result)
      mutate = ->(v) { case v; when Hash then v.each_value { |x| mutate.call(x) }; v['__ownership__'] = nil; when Array then v.each { |x| mutate.call(x) }; v << nil; when String then v << "\0"; end }
      mutate.call(result)
      raise 'input mutated through result' unless before == Marshal.dump(request)
      output = {'ok' => true, 'result' => detached}
    rescue MAM::SDS::SDSError => error
      output = {'ok' => false, 'error' => {'kind' => 'SDSError', 'message' => error.message}}
    end
    raise 'input mutated' unless before == Marshal.dump(request)
    puts JSON.generate(output)
    STDOUT.flush
  end
else
  abort 'invalid arguments'
end
