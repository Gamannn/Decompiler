# Palkeoramix decompiler. 

def _fallback(?) payable: # default function
  stop

def zeroXSwap(address to, address forwarder, bytes args) payable: 
  require calldata.size - 4 >= 96
  require args <= unknown10000000()
  require args + 36 <= calldata.size
  require args.length <= unknown10000000() and args + args.length + 36 <= calldata.size
  mem[128 len args.length] = args[all]
  mem[args.length + 128] = 0
  mem[ceil32(args.length) + 128 len floor32(args.length)] = call.data[args + 36 len floor32(args.length)]
  mem[ceil32(args.length) + floor32(args.length) + -(args.length % 32) + 160 len args.length % 32] = mem[floor32(args.length) + -(args.length % 32) + 160 len args.length % 32]
  call forwarder with:
     funct Mask(32, -(8 * ceil32(args.length) + -args.length + 4) + 256, 0) >> -(8 * ceil32(args.length) + -args.length + 4) + 256
     value call.value wei
       gas gas_remaining wei
      args mem[ceil32(args.length) + 132 len args.length - 4]
  if return_data.size:
      log forwarderCall(bool success=bool(ext_call.success))
  else:
      mem[ceil32(args.length) + 128] = bool(ext_call.success)
      log forwarderCall(bool success):
                        Mask(8 * -ceil32(args.length) + args.length + 32, 0, 0),
                        mem[args.length + 160 len -args.length + ceil32(args.length)],


