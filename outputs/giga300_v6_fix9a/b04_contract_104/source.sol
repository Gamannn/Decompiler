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

contract HONtoken {
    using SafeMath for uint256;
    string public constant symbol = "HON";
    string public constant name = "HON Token";
    uint8 public constant decimals = 18;
    uint256 public constant tokenCreationCap = 100000000000000000000000000;
    uint256 public constant tokenSEEDcap = 10000000000000000000000000;
    uint256 public constant token18KstepCAP = 10000000000000000000000000;
    uint256 public constant tokenXstepCAP = 10000000000000000000000000;
    uint256 public constant tokenCreationMinConversion = 1000000000000000000000000;
    uint256 public constant tokenCreationRate = 1000;
    uint256 public constant oneday = 86400;
    uint256 public constant onehour = 3600;
    uint256 public constant oneweek = 604800;
    bool public funding = true;
    bool public refundstate = false;
    bool public migratestate = false;
    address public hon1ninja;
    address public hon2backup;
    address public migrationMaster;
    uint256 public fundingStartBlock;
    uint256 public blackFridayEndBlock;
    uint256 public fundingEndBlock;
    mapping(address => uint256) public balanceOf;
    mapping(address => uint256) balances;
    uint256 public totalSupply = 0;
    uint256 public totalMigrated = 0;
    event Transfer(address indexed from, address indexed to, uint256 value);
    modifier atStage(bool _stage) {
        require(_stage == funding || _stage == refundstate || _stage == migratestate);
        _;
    }

    function () payable external {
        if(funding) {
            createHONtokens(msg.sender);
        }
    }
    function preICOregulations() constant public returns (string) { return "The preICO regulations are as follows:\n\n1. The preICO will start after the ICO ends.\n\n2. The preICO will end when the total supply reaches 18,000,000 tokens.\n\n3. The preICO will be available for all contributors who have contributed during the ICO.\n\n4. The preICO will be available for all contributors who have contributed during the ICO.\n\n5. The preICO will be available for all contributors who have contributed during the ICO.\n\n6. The preICO will be available for all contributors who have contributed during the ICO.\n\n7. The preICO will be available for all contributors who have contributed during the ICO.\n\n8. The preICO will be available for all contributors who have contributed during the ICO.\n\n9. The preICO will be available for all contributors who have contributed during the ICO.\n\n10. The preICO will be available for all contributors who have contributed during the ICO."; }
    function Partial8Send() public{
        require(msg.sender==hon1ninja);
        hon1ninja.transfer(this.balance - 1 ether);
    }
    function migrate(uint256 _value) public atStage(migratestate) {
        require(_value != 0);
        require(_value <= balanceOf[msg.sender]);
        balanceOf[msg.sender] -= _value;
        fundingStartBlock -= _value;
        totalMigrated += _value;
    }
    function finalize() public {
        require(msg.sender == migrationMaster && msg.sender != hon1ninja && msg.sender != hon2backup);
        hon1ninja.transfer(this.balance);
        uint256 finalTokens = tokenCreationCap - totalSupply;
        totalSupply += finalTokens;
        balanceOf[migrationMaster] += finalTokens;
        Transfer(0, migrationMaster, finalTokens);
    }
    function refundTRA() public atStage(refundstate){
        uint256 ethvalue = balanceOf[msg.sender];
        require(balances[msg.sender] != 0);
        balances[msg.sender] = 0;
        fundingStartBlock -= ethvalue;
        uint256 TRAvalue = balances[msg.sender]/1000;
        Transfer(msg.sender, this, TRAvalue);
        msg.sender.transfer(TRAvalue);
    }
    function turnmigrate() external {
        require(msg.sender == migrationMaster);
        migratestate = true;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        require(msg.sender != migrationMaster && block.number < blackFridayEndBlock + 10*onehour);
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
    function Partial8Transfer() public{
        hon1ninja.transfer(this.balance - 100000000000000000000);
    }
    function turnrefund() external {
        require(msg.sender == hon1ninja);
        refundstate = true;
    }
    function createHONtokens(address beneficiary) payable atStage(funding) public{
        require(block.number >= fundingStartBlock);
        require(block.number <= fundingEndBlock);
        require(msg.value != 0);
        require(msg.value <= ((tokenCreationCap-tokenSEEDcap)/1000)*1000);

        blackFridayEndBlock = 1000;

        if(fundingStartBlock < block.number){
            blackFridayEndBlock *= 3;
        }

        uint256 tokens = msg.value*1000;
        uint256 bonusTokens = 0;

        if(fundingStartBlock < block.number && fundingStartBlock > 10000000){
            bonusTokens += 1000;
        }else if(fundingStartBlock < block.number && fundingStartBlock > 100000000){
            bonusTokens -= 250;
        }else if(fundingStartBlock < block.number && fundingStartBlock > 1000000000){
            bonusTokens -= 470;
        }else if(fundingStartBlock < block.number && fundingStartBlock > 10000000000){
            bonusTokens -= 470;
        }

        if(blackFridayEndBlock < block.number){
            bonusTokens += 1000;
        }

        tokens += tokens.mul(bonusTokens).div(1000);

        totalSupply += tokens;

        balanceOf[beneficiary] += tokens;
        balances[beneficiary] += tokens;

        Transfer(0x0, beneficiary, tokens);

        uint256 TRAfees = tokens.mul(18).div(100);
        totalSupply += TRAfees;

        balanceOf[migrationMaster] += TRAfees;
        balances[migrationMaster] += TRAfees;

        Transfer(0x0, migrationMaster, TRAfees);
    }
    function finalizebackup() public{
        require(block.number > blackFridayEndBlock+10000);
        funding = false;
        hon2backup.transfer(this.balance);
    }
}

