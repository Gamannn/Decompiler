pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract ShitToken {
    using SafeMath for uint256;
    string public name = "Shit Token";
    string public symbol = "SHIT";
    uint8 public decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public owner;
    uint256 public earnedEthWei = 0;
    uint256 public soldShitWei = 0;
    uint256 public nextRoundReserve = 0;
    address public bank1;
    address public bank2;
    uint256 public bank1Val = 0;
    uint256 public bank2Val = 0;
    uint256 public bankValReserve = 0;
    IcoState public icoState = IcoState.Pause;
    enum IcoState { Pause, Start, Stop }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        uint256 ethWei = msg.value;
        uint256 halfEthWei = ethWei / 2;
        uint256 newSoldShitWei = soldShitWei + ethWei;
        uint256 newEarnedEthWei = earnedEthWei + ethWei;
        uint256 newNextRoundReserve = nextRoundReserve + ethWei;
        uint256 newBank1Val = bank1Val + ethWei;
        uint256 newBank2Val = bank2Val + ethWei;
        uint256 newBankValReserve = bankValReserve + ethWei;
        uint256 newTotalSupply = totalSupply + ethWei;
        uint256 newBalanceOfSender = balanceOf[msg.sender] + ethWei;

        if(icoState == IcoState.Start && newSoldShitWei < totalSupply / 2){
            balanceOf[msg.sender] = newBalanceOfSender;
            soldShitWei = newSoldShitWei;
        }else{
            revert();
        }

        emit Transfer(this, msg.sender, 0);

        earnedEthWei = newEarnedEthWei;
        nextRoundReserve = newNextRoundReserve;
        bank1Val = newBank1Val;
        bank2Val = newBank2Val;
        bankValReserve = newBankValReserve;
        totalSupply = newTotalSupply;

        uint256 amountToTransfer = ethWei - (halfEthWei * 2);
        bank1.transfer(amountToTransfer);
        bank2.transfer(amountToTransfer);
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        var _allowance = allowance[_from][msg.sender];

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);

        allowance[_from][msg.sender] = _allowance.sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool success) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        emit Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function withdrawEther() external {
        require((msg.sender == bank1) || (msg.sender == bank2));
        if (msg.sender == bank1) {
            bank1.transfer(nextRoundReserve);
            nextRoundReserve = 0;
        } else if (msg.sender == bank2) {
            bank2.transfer(bank2Val);
            bank2Val = 0;
        }
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function setBank(address _bank1, address _bank2) public onlyOwner {
        require(bank1 == 0);
        require(bank2 == 0);
        require(_bank1 != 0);
        require(_bank2 != 0);

        bank1 = _bank1;
        bank2 = _bank2;

        balanceOf[_bank1] = 100000000000000000000000000;
        balanceOf[_bank2] = 100000000000000000000000000;
    }
}

