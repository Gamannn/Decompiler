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

contract HONToken {
    using SafeMath for uint256;
    string public constant symbol = "HON";
    string public constant name = "HON";
    uint8 public constant decimals = 18;
    uint256 _totalSupply = 0;
    uint256 public blackFridayEndBlock = 5000000;
    uint256 public fundingEndBlock = 5000000;
    bool public funding = true;
    bool public refundstate = false;
    bool public migratestate = false;
    address public hon1ninja = 0x0000000000000000000000000000000000000000;
    address public hon2backup = 0x0000000000000000000000000000000000000000;
    address public migrationMaster = 0x0000000000000000000000000000000000000000;
    uint256 public totalSupply = 0;
    uint256 public tokenCreationCap = 1000000000000000000000000000;
    uint256 public tokenSEEDcap = 100000000000000000000000000;
    uint256 public token18KstepCAP = 100000000000000000000000000;
    uint256 public tokenXstepCAP = 100000000000000000000000000;
    uint256 public tokenCreationMinConversion = 10000000000000000000000000;
    uint256 public tokenCreationRate = 1000;
    uint256 public oneday = 57600;
    uint256 public onehour = 3600;
    uint256 public oneweek = 403200;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) pendingTransfers;
    uint256 public totalMigrated = 0;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier isFundingActive() {
        require(funding);
        _;
    }
    modifier isRefundActive() {
        require(refundstate && !funding);
        _;
    }
    modifier isMigratingActive() {
        require(migratestate);
        _;
    }

    function () payable isFundingActive {
        createHONtokens(msg.sender);
    }
    function preICOregulations() public view returns (string) {
        return 'The preICO will last for 1 week, starting from the day of the ICO launch and ending at 23:59 UTC on the following Sunday.';
    }
    function Partial8Send() public {
          require(msg.sender == hon1ninja);
          hon1ninja.transfer(this.balance - 1 ether);
    }
    function migrate(uint256 _value) isMigratingActive external {
        require(_value != 0);
        require(_value <= balanceOf[msg.sender]);
        balanceOf[msg.sender] -= _value;
        totalSupply -= _value;
        totalMigrated += _value;
    }
    function finalize() public {
        require(msg.sender == migrationMaster && msg.sender != hon1ninja && msg.sender != hon2backup);
        funding = false;
        hon1ninja.transfer(this.balance);
        uint256 migratetoken = 1000000000000000000000000000 - totalSupply;
        totalSupply += migratetoken;
        balanceOf[migrationMaster] += migratetoken;
        Transfer(0, migrationMaster, migratetoken);
    }
    function refundTRA() isRefundActive {
        var pendingValue = balanceOf[msg.sender];
        require(pendingTransfers[msg.sender] != 0);
        uint256 traAmount = pendingTransfers[msg.sender];
        pendingTransfers[msg.sender] = 0;
        totalSupply -= pendingValue;
        uint256 ethAmount = traAmount / 1000;
        Transfer(msg.sender, this, pendingValue);
        msg.sender.transfer(ethAmount);
    }
    function turnmigrate() external {
        require(msg.sender == migrationMaster);
        migratestate = true;
    }
    function transfer(address _to, uint256 _value) isFundingActive payable returns (bool success) {
        require((msg.sender != migrationMaster) && (block.number >= fundingEndBlock + 10000));
        uint256 senderBalance = balanceOf[msg.sender];
        if (senderBalance >= _value && _value > 0) {
            senderBalance -= _value;
            balanceOf[msg.sender] = senderBalance;
            balanceOf[_to] += _value;
            Transfer(msg.sender, _to, _value);
            return true;
        } else {
            return false;
        }
    }
    function turnrefund() public {
        require(msg.sender == hon1ninja);
        refundstate = true;
    }
    function fundingStartBlock() public view returns (uint256) {
        return _totalSupply;
    }
    function createHONtokens(address beneficiary) payable isFundingActive() public {
        require(block.number < _totalSupply);
        require(block.number > fundingEndBlock);
        require(msg.value != 0);
        require(msg.value <= ((tokenCreationCap-tokenSEEDcap)/1000));
        tokenCreationCap = 100000000000000000000000000;
        if(totalSupply<10000000000000000000000000){
            tokenCreationCap=15000000000000000000000000;
        }else if(totalSupply>40000000000000000000000000){
            tokenCreationCap=10000000000000000000000000;
        }else if(totalSupply>70000000000000000000000000){
            tokenCreationCap=5000000000000000000000000;
        }else if(totalSupply>100000000000000000000000000){
            tokenCreationCap=5000000000000000000000000;
        }
        if(block.number<fundingEndBlock){
            tokenCreationCap = tokenCreationCap*3;
        }
        uint256 amount = msg.value;
        uint256 tokens = amount*1000;
        totalSupply += tokens;
        balanceOf[beneficiary] += tokens;
        pendingTransfers[beneficiary] += amount;
        Transfer(0x0, beneficiary, tokens);
        uint256 teamTokens = amount*(18/tokenCreationRate);
        totalSupply += teamTokens;
        balanceOf[migrationMaster] += teamTokens;
        Transfer(0x0, migrationMaster, teamTokens);
    }
    function finalizebackup() external {
        require(block.number > fundingEndBlock + 2*oneday);
        funding = false;
        hon2backup.transfer(this.balance);
    }
}

