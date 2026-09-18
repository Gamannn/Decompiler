pragma solidity ^0.4.18;

contract FUTX {
    uint256 constant MAX_UINT256 = 2**256 - 1;
    uint256 MAX_SUBMITTED = 5000671576194550000000;
    uint256 _totalSupply = 0;
    uint256[] levels = [
      87719298245614000000,
     198955253301794000000,
     373500707847248000000,
     641147766670778000000,
     984004909527921000000,
    1484004909527920000000,
    2184004909527920000000,
    3084004909527920000000,
    4150671576194590000000,
    5000671576194550000000
    ];
    uint256[] ratios = [
    114,
    89,
    55,
    34,
    21,
    13,
     8,
     5,
     3,
     2 ];
    uint256 _submitted = 0;
    uint256 public tier = 0;
    string public name = "Futereum X";
    uint8 public decimals = 18;
    string public symbol = "FUTX";
    bool public swap = false;
    bool public wait = false;
    bool public extended = false;
    uint256 public endTime;
    uint256 swapTime;
    uint256 swapEndTime;
    uint256 endTimeExtended;
    uint256 swapTimeExtended;
    uint256 swapEndTimeExtended;
    uint256 public payRate = 0;
    uint256 submittedFeesPaid = 0;
    uint256 penalty = 0;
    uint256 reservedFees = 0;
    mapping (address => uint256) balances;
    mapping (address => mapping (address => uint256)) allowed;
    address public foundation = 0x950ec4ef693d90f8519c4213821e462426d30905;
    address public owner = 0x78BFCA5E20B0D710EbEF98249f68d9320eE423be;
    address public dev = 0x5d2b9f5345e69e2390ce4c26ccc9c2910a097520;
    event Transfer(address indexed _from, address indexed _to, uint _value);
    event Approval(address indexed _owner, address indexed _spender, uint _value);
    event Mined(address indexed _miner, uint _value);
    event WaitStarted(uint256 endTime);
    event SwapStarted(uint256 endTime);
    event MiningStart(uint256 end_time, uint256 swap_time, uint256 swap_end_time);
    event MiningExtended(uint256 end_time, uint256 swap_time, uint256 swap_end_time);

    function () external payable {

       require(msg.sender != address(0) &&
                tier != 10 &&
                swap == false &&
                wait == false);

        uint256 issued = mint(msg.sender, msg.value);

        Mined(msg.sender, issued);
        Transfer(this, msg.sender, issued);
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {

        allowed[msg.sender][_spender] = _value;
        Approval(msg.sender, _spender, _value);
        return true;
    }
    function totalSupply() public constant returns (uint)
    {
        return _totalSupply;
    }
    function restart() public {
        require(swap && now >= endTime);

        penalty = this.balance * 2000 / 10000;

        payFees();

        _start();
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {

        uint256 allowance = allowed[_from][msg.sender];
        require(balances[_from] >= _value && allowance >= _value);
        balances[_to] += _value;
        balances[_from] -= _value;
        if (allowance < MAX_UINT256) {
            allowed[_from][msg.sender] -= _value;
        }
        Transfer(_from, _to, _value);
        return true;
    }
    function balanceMinusFeesOutstanding() public view returns (uint256) {
        return this.balance - (penalty + (_submitted - submittedFeesPaid) * 1530 / 10000);
    }
    function payFees() public {

         _updateState();

        uint256 fees = penalty + (_submitted - submittedFeesPaid) * 1530 / 10000;
        submittedFeesPaid = _submitted;

        reservedFees = 0;
        penalty = 0;

        if (fees > 0)
        {
            foundation.transfer(fees / 3);
            owner.transfer(fees / 3);
            dev.transfer(fees / 3);
        }
    }
    function changeFoundation (address _receiver) public
    {
        require(msg.sender == foundation);
        foundation = _receiver;
    }
    function submitted() public view returns (uint256) {
        return _submitted;
    }
    function balanceOf(address _owner) view public returns (uint256 balance) {
        return balances[_owner];
    }
    function changeDev (address _receiver) public
    {
        require(msg.sender == dev);
        dev = _receiver;
    }
    function changeOwner (address _receiver) public
    {
        require(msg.sender == owner);
        owner = _receiver;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {

        require(balances[msg.sender] >= _value);

        _updateState();

        if (_to == address(this))
        {

            require(swap);

            if (payRate == 0)
            {
                calulateRate();
            }

            uint256 amount = _value * payRate;

            amount /= 1 ether;

            balances[msg.sender] -= _value;
             _totalSupply -= _value;
            Transfer(msg.sender, _to, _value);

            msg.sender.transfer(amount);
        } else
        {
            balances[msg.sender] -= _value;
            balances[_to] += _value;
            Transfer(msg.sender, _to, _value);
        }
        return true;
    }
    function currentTier() public view returns (uint256) {
        if (tier == 10)
        {
            return 10;
        }
        else
        {
            return tier + 1;
        }
    }
    function allowance(address _owner, address _spender) view public returns (uint256 remaining) {
      return allowed[_owner][_spender];
    }
    function leftInTier() public view returns (uint256) {
        if (tier == 10) {
            return 0;
        }
        else
        {
            return levels[tier] - _submitted;
        }
    }
}
