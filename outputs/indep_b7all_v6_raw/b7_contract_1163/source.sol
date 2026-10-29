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

contract Token {
    using SafeMath for uint256;
    address public owner;
    bool public halted;
    string public name;
    string public symbol;
    string public version = 'V1';
    uint8 constant public decimals = 18;
    uint256 public totalSupply;
    uint256 public totalSupply_;
    uint256 public AVAILABLE_AIRDROP_SUPPLY;
    uint256 public AVAILABLE_BONUS_SUPPLY;
    uint256 public AVAILABLE_FOUNDER_SUPPLY;
    uint256 public AVAILABLE_OWNER_SUPPLY;
    uint256 public AVAILABLE_TEAMS_SUPPLY;
    uint256 public claimedTokens;
    address[] public holders;
    address public icoAddress;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    mapping(address => bool) public airdrops;
    mapping(address => uint256) public holderNumber;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event Mint(address indexed to, uint256 amount);
    event Burn(address indexed burner, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {
        require(!halted);
        _;
    }
    modifier onlyInEmergency {
        require(halted);
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    function AVAILABLE_FOUNDER_SUPPLY_ADDRESS() public view returns (address) {
        return 0xAC762012330350Dd97CC64B133536F8E32193A8;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowance[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function AVAILABLE_BONUS_SUPPLY_ADDRESS() public view returns (address) {
        return 0xDE59297Bf5D1d1B9D38d8F50E55A270EB9AE136e;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        require(_to != address(0));
        require(balanceOf[_from] >= _value);
        require(allowance[_from][msg.sender] >= _value);

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = allowance[_from][msg.sender].sub(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function AVAILABLE_OWNER_SUPPLY_ADDRESS() public view returns (address) {
        return 0xE2D9B8259F74A46B5E3F74A30C7867BE0A5F5185;
    }
    function SALES_SUPPLY() public view returns(string) { return "C5[#]SbzkY@"; }
    function halt() external onlyOwner {
        halted = true;
    }
    function _burn(address _from, uint256 _value) onlyOwner public {
        require(_value <= balanceOf[_from]);

        balanceOf[_from] -= _value;
        totalSupply -= _value;
        emit Burn(_from, _value);

        if (_from != address(0)) {
            totalSupply = totalSupply.sub(_value);
            balanceOf[_from] = balanceOf[_from].sub(_value);
            emit Transfer(_from, address(0), _value);
        } else {
            revert();
        }
    }
    function RATE() public view returns (uint256) {
        return 1000;
    }
    function decimalFactor() public view returns (uint256) {
        return 10 ** uint256(decimals);
    }
    function getHoldersCount() public view returns (uint256) {
        return holders.length;
    }
    function AVAILABLE_TEAMS_SUPPLY_ADDRESS() public view returns (address) {
        return 0x9888375F4663891770DAAAF9286d97D44FeFc82E;
    }
    function mintToken(address target, uint256 tokenAmount) onlyOwner public {
        balanceOf[target] += tokenAmount;
        totalSupply += tokenAmount;
        emit Transfer(0, this, tokenAmount);
        emit Transfer(this, target, tokenAmount);
    }
    function AVAILABLE_AIRDROP_SUPPLY_ADDRESS() public view returns (address) {
        return 0x28970854BFA61C0D6Fe56CC9DAaE5271CEAEC09;
    }
    function TOTAL_SUPPLY() public view returns (uint256) {
        return 100000000000000000000000000;
    }
    function _burnFrom(address _from, uint256 _value) public onlyOwner {
        require(_value <= balanceOf[_from]);
        require(_value <= allowance[_from][msg.sender]);

        balanceOf[_from] -= _value;
        allowance[_from][msg.sender] -= _value;
        totalSupply -= _value;
        emit Burn(_from, _value);
        emit Transfer(_from, msg.sender, _value);
        emit Approval(_from, msg.sender, allowance[_from][msg.sender]);
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(balanceOf[msg.sender] > 0);

        require(_value <= balanceOf[msg.sender]);

        if (_to != address(0)) {
            require(_value > 0);
            if (msg.sender == _to) {
                balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
                balanceOf[_to] = balanceOf[_to].add(_value);
                emit Transfer(msg.sender, _to, _value);
            } else {
                revert();
            }
        } else {
            revert();
        }
    }
    function setICO(address ico) external onlyOwner {
        require(ico != 0x0);
        require(icoAddress == 0x0);
        require(totalSupply_ == 100000000000000000000000000);

        balanceOf[ico] = 100000000000000000000000000;
        emit Transfer(0x0, ico, 100000000000000000000000000);
        icoAddress = ico;
        totalSupply_ = 100000000000000000000000000;
    }
    function unhalt() external onlyOwner onlyInEmergency {
        halted = false;
    }
    function airDrop_many(address[] addresses, uint256[] amounts) public onlyOwner {
        require(addresses.length > 0 && addresses.length < 1000);
        require(amounts.length > 0 && amounts.length < 1000);

        for (uint i = 0; i < addresses.length; i++) {
            airDrop_one(addresses[i], amounts[i]);
        }
    }
    function airDrop_one(address addr, uint256 tokens) private onlyOwner {
        require(addr != 0x0);
        require(tokens > 0);
        require(AVAILABLE_AIRDROP_SUPPLY >= tokens);

        if (!airdrops[addr]) {
            holders.push(addr);
            holderNumber[addr] = holders.length - 1;
            airdrops[addr] = true;
        }

        balanceOf[addr] += tokens;
        claimedTokens += tokens;
        totalSupply_ += tokens;
        totalSupply += tokens;
        AVAILABLE_AIRDROP_SUPPLY -= tokens;

        emit Transfer(0x0, addr, tokens);
    }
    function MIN_HOLDER_TOKENS() public view returns (uint256) {
        return 100000000000000000;
    }
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0));
        OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function airDrop(address[] addresses, uint256 tokens) onlyOwner public {
        require(tokens > 0);
        uint256 tokenAmount = tokens * 1 ether;
        for (uint i = 0; i < addresses.length; i++) {
            if (!airdrops[addresses[i]]) {
                airdrops[addresses[i]] = true;
                uint256 amount = tokenAmount;
                if (balanceOf[msg.sender] < amount) {
                    require(amount > 0);
                    require(amount != msg.sender);
                    require(balanceOf[msg.sender] > amount);
                    balanceOf[msg.sender] = balanceOf[msg.sender].sub(amount);
                    balanceOf[addresses[i]] = balanceOf[addresses[i]].add(amount);
                    emit Transfer(msg.sender, addresses[i], amount);
                }
            }
        }
        claimedTokens = claimedTokens.sub(tokenAmount);
        claimedTokens = claimedTokens.add(tokenAmount);
        emit Mint(icoAddress, claimedTokens);
    }
}

